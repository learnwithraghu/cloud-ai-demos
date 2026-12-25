# Studio transcript: The Power of DuckDB

## Opening

Can a small machine analyse a file that's far bigger than its memory, without even downloading it?

Usually, the answer starts with a lot of setup. You download the file, wait, find enough disk space, load it into a database, and then you can finally ask your first question. Or you spin up a cluster.

DuckDB takes a different route. It's a database that runs as a single program, with no server to set up. Think of it as SQLite, but built for analytics.

The file we'll use is in a format called Parquet. A normal text file stores data row by row. Parquet stores it column by column, and keeps a small summary of what's inside. So if your question only needs one column, DuckDB can ask the web server for just that part.

That's a big deal. Data keeps growing, but your question often touches only a small slice of it. Why move all of it?

We're going to point DuckDB at a public file of about 14 gigabytes, limit its memory to 500 megabytes, and start asking questions.

Let's practice hands on with a quick demo in KodeKloud Lab—your personal practice playground, where you learn by practicing and learn by doing, just like this.

## Closing

So that's the power of DuckDB: SQL on a huge file across the internet, from one small program, without downloading the file or building a cluster.

If you'd like to go deeper, do check out our detailed data and cloud courses on KodeKloud, where you can practise these topics with hands-on labs. Visit kodekloud.com to explore the courses and start learning by doing.

Now tell me in the comment box: what's the biggest file you've ever had to download just to answer one small question?

Thanks for watching, and I'll see you in the next video.
