# Compiler and flags
CC := clang
CFLAGS := -Wall -Wextra -fobjc-arc

# Target and source files
TARGET := speech
SRC := speech.m

# Default target
all: $(TARGET)

# Build and run the target when calling `make speech`
$(TARGET): $(SRC)
	$(CC) $(CFLAGS) -framework Foundation -framework Speech -framework AVFoundation -o $(TARGET) $(SRC)

speech: $(TARGET)
	./$(TARGET)

# Clean up
clean:
	rm -f $(TARGET)

# Phony targets
.PHONY: all clean speech
