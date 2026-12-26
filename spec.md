# Virtual Sensor Interface

Input: practice-data.csv (synthetic)

• sample_id: reading ID
• timestamp: time (UTC)
• sensor: voltage (V), current (A), temperature (C)
• value: number
• threshold: number, same unit as value
• status: open, pending or closed

Output: output.csv (sample_id, sensor, unit, result)

Results: OK, Too high, Missing or wrong data

Units are assumed.