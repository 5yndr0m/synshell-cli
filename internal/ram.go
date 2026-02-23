package internal

import (
	"os"
	"strconv"
	"strings"
)

func GetRAMUsage() float64 {
	contents, _ := os.ReadFile("/proc/meminfo")
	lines := strings.Split(string(contents), "\n")

	var total, available float64

	for _, line := range lines {
		if strings.HasPrefix(line, "MemTotal:") {
			fields := strings.Fields(line)
			total, _ = strconv.ParseFloat(fields[1], 64)
		}
		if strings.HasPrefix(line, "MemAvailable:") {
			fields := strings.Fields(line)
			available, _ = strconv.ParseFloat(fields[1], 64)
		}
	}

	if total == 0 {
		return 0
	}
	return 100 * (1.0 - available/total)
}
