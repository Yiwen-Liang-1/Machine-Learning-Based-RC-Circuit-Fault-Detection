# Machine-Learning-Based-RC-Circuit-Fault-Detection

This is my 2026 winter break personal project.

PLEASE REFER TO INSTRUCTION.TXT FOR DETAILS ON HOW TO NAVIGATE THESE PROGRAMS

Motivation: When building and testing a circuit, seeing an output waveform different from what is expected and trying to debug takes time, negatively impacting working efficiency. What if we have a tool that can scan the waveform and automatically determine where the issue potentially lies?

Description: This python program is based on a classical RC circuit. User can customize the range for resistance and capacitance for five circuit conditions -- normal, R too low, R too high, C too low, C too high, enter the amount of samples they wish to generate for each condition, as well as defining the voltage and current noise level. Then the program will generate measured capacitor voltage and circuit current in small time intervals, send 80% data to train the random forest, and use 20% of data samples to test the trained model and calculates the accuracy. Next, all samples are reused to retrain the random forest, after which user can generate one set of data they want to test by entering new resistance and capacitance values, and the model will predict which circuit condition this set of data falls under.
