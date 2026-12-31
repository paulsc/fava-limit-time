# fava-default-time

A small [Fava](https://github.com/beancount/fava) extension that applies a 
default time filter when none is set.

On a large ledger, clearing the date filter on a busy account can make Fava 
hang while it loads every transaction. With this extension, an empty date 
filter means **this year**.

## Installation

```bash
uv pip install git+https://github.com/paulsc/fava-default-time
```

## Usage

Add this to your ledger and restart Fava:

```beancount
2010-01-01 custom "fava-extension" "fava_limit_time"
```
