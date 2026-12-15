# picoLM
(technically) A very very very tiny language model.

<br>

## Setup:
1. Clone the repo, and go to the build directory
```bash
git clone https://github.com/coolNaN16/picoLM
cd picoLM/build
```


<br>

2. Parse a text, and feed it to the Markov-chain
```bash
make parse
```
> `make parse` will parse every file in `/setup/inputs`,
> so if you want to add more sources, just add them to `/setup/inputs`, just make sure it's a plain text file.

<br>

3. Compile, and run the code

```bash
make build
./picoLM.output
```
> You can also run `make full` to parse, build, and run the code.

<br>
