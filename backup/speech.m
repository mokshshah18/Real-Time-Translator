#import <Foundation/Foundation.h>
#import <Speech/Speech.h>
#import <AVFoundation/AVFoundation.h>

int main(int argc, const char * argv[]) {
    @autoreleasepool {
        NSLog(@"Starting speech recognition...");
        
        // Create a dispatch group to handle async operations
        dispatch_group_t group = dispatch_group_create();
        dispatch_group_enter(group);
        
        __block BOOL authGranted = NO;
        
        // Check for speech recognition permission
        [SFSpeechRecognizer requestAuthorization:^(SFSpeechRecognizerAuthorizationStatus status) {
            switch (status) {
                case SFSpeechRecognizerAuthorizationStatusAuthorized:
                    NSLog(@"Speech recognition authorized");
                    authGranted = YES;
                    break;
                case SFSpeechRecognizerAuthorizationStatusDenied:
                    NSLog(@"Speech recognition denied");
                    break;
                case SFSpeechRecognizerAuthorizationStatusRestricted:
                    NSLog(@"Speech recognition restricted");
                    break;
                case SFSpeechRecognizerAuthorizationStatusNotDetermined:
                    NSLog(@"Speech recognition not determined");
                    break;
            }
            dispatch_group_leave(group);
        }];
        
        // Wait for authorization to complete
        dispatch_group_wait(group, DISPATCH_TIME_FOREVER);
        
        if (!authGranted) {
            NSLog(@"Speech recognition not authorized. Exiting.");
            return 1;
        }
        
        // Request microphone permission
        dispatch_group_enter(group);
        __block BOOL micGranted = NO;
        
        [[AVAudioSession sharedInstance] requestRecordPermission:^(BOOL granted) {
            micGranted = granted;
            if (granted) {
                NSLog(@"Microphone access granted");
            } else {
                NSLog(@"Microphone access denied");
            }
            dispatch_group_leave(group);
        }];
        
        dispatch_group_wait(group, DISPATCH_TIME_FOREVER);
        
        if (!micGranted) {
            NSLog(@"Microphone access not granted. Exiting.");
            return 1;
        }
        
        // Create recognizer
        NSLocale *locale = [[NSLocale alloc] initWithLocaleIdentifier:@"en-US"];
        SFSpeechRecognizer *recognizer = [[SFSpeechRecognizer alloc] initWithLocale:locale];
        
        if (!recognizer || !recognizer.isAvailable) {
            NSLog(@"Speech recognizer not available for locale");
            return 1;
        }
        
        // Configure audio session
        AVAudioSession *audioSession = [AVAudioSession sharedInstance];
        NSError *sessionError = nil;
        
        if (![audioSession setCategory:AVAudioSessionCategoryRecord 
                                  mode:AVAudioSessionModeMeasurement 
                               options:AVAudioSessionCategoryOptionDuckOthers 
                                 error:&sessionError]) {
            NSLog(@"Error setting audio session category: %@", sessionError);
            return 1;
        }
        
        if (![audioSession setActive:YES error:&sessionError]) {
            NSLog(@"Error activating audio session: %@", sessionError);
            return 1;
        }
        
        // Set up audio engine
        AVAudioEngine *audioEngine = [[AVAudioEngine alloc] init];
        AVAudioInputNode *inputNode = [audioEngine inputNode];
        
        // Get the input format - don't assume it exists
        AVAudioFormat *inputFormat = [inputNode outputFormatForBus:0];
        if (!inputFormat) {
            NSLog(@"Could not get input format");
            return 1;
        }
        
        NSLog(@"Input format: %@", inputFormat);
        
        SFSpeechAudioBufferRecognitionRequest *request = [[SFSpeechAudioBufferRecognitionRequest alloc] init];
        request.shouldReportPartialResults = YES;
        
        // Install tap with error handling
        @try {
            [inputNode installTapOnBus:0 
                            bufferSize:1024 
                                format:inputFormat 
                                 block:^(AVAudioPCMBuffer *buffer, AVAudioTime *when) {
                if (buffer && buffer.frameLength > 0) {
                    [request appendAudioPCMBuffer:buffer];
                }
            }];
        } @catch (NSException *exception) {
            NSLog(@"Error installing tap: %@", exception);
            return 1;
        }
        
        // Prepare and start audio engine
        [audioEngine prepare];
        NSError *audioError = nil;
        
        if (![audioEngine startAndReturnError:&audioError]) {
            NSLog(@"Error starting audio engine: %@", audioError);
            return 1;
        }
        
        NSLog(@"Listening... Speak now!");
        
        // Start recognition task with strong reference
        __block SFSpeechRecognitionTask *recognitionTask = [recognizer recognitionTaskWithRequest:request 
                                                                                    resultHandler:^(SFSpeechRecognitionResult *result, NSError *error) {
            if (result) {
                NSString *transcription = result.bestTranscription.formattedString;
                NSLog(@"Transcription: %@", transcription);
                
                // Optional: Stop after getting final result
                if (result.isFinal) {
                    NSLog(@"Final result received");
                }
            }
            
            if (error) {
                NSLog(@"Recognition error: %@", error);
                // Optionally restart or handle error
            }
        }];
        
        if (!recognitionTask) {
            NSLog(@"Failed to create recognition task");
            [audioEngine stop];
            return 1;
        }
        
        // Keep the app running
        NSLog(@"Press Ctrl+C to stop...");
        
        // Set up signal handler for clean shutdown
        signal(SIGINT, ^(int sig) {
            NSLog(@"Shutting down...");
            [audioEngine stop];
            [inputNode removeTapOnBus:0];
            [recognitionTask cancel];
            exit(0);
        });
        
        [[NSRunLoop mainRunLoop] run];
    }
    return 0;
}