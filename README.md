# Movie Recommendation Engine 

A Python-based recommendation engine that suggests movies based on user-selected genres and tracks previously recommended movies using a JSON persistence system.

## Features

* Genre-based recommendations (Action, Comedy, Mystery)
* Avoids repeating previously suggested movies
* Stores recommendation history using JSON
* Simple and interactive command-line interface

## How It Works

* The user selects a genre
* The system randomly selects a movie from that category
* Previously recommended movies are stored in `rengine.json`
* The engine avoids recommending the same movie twice

## Installation & Usage

1. Clone the repository:

```
git clone https://github.com/rcodes-ix/movie-recommendation-engine.git
```

2. Navigate to the folder:

```
cd movie-recommendation-engine
```

3. Run the program:

```
python Re_Engine.py
```

## Project Structure

* `Re_Engine.py` → Main recommendation logic
* `rengine.json` → Stores user recommendation history

## Limitations

* Limited dataset (hardcoded movie lists)
* No personalization beyond history tracking
* No advanced recommendation algorithms

## Future Improvements

* Expand movie database
* Add user rating system
* Implement smarter recommendation logic
* Build a graphical interface

## Author

Created by Rekik Samson
