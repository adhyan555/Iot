#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>

int main() {
    srand(time(NULL));
    while (1) {
        float temperature = 24.0 + (rand() % 40) / 10.0; // 24.0 - 27.9 C
        int humidity = 40 + rand() % 21; // 40 - 60 %
        FILE *fp = fopen("sensor_data.txt", "w");
        if (fp) {
            fprintf(fp, "%.1f %d\n", temperature, humidity);
            fclose(fp);
        }
        sleep(2);
    }
    return 0;
} 