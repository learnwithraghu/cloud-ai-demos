# Studio transcript: I Let AI Run rm -rf / on AWS

## Opening

Would you let an AI run any command it likes on your machine?

AI agents don't just chat anymore. They write code, and then they run it. And code can be wrong. One empty variable can turn a script that cleans a folder into a command that tries to delete everything.

So where should that code run? Not on your laptop, and not next to your production data. It needs a sandbox, a separate place where a mistake can't spread.

In June 2026, AWS launched Lambda MicroVMs for exactly this kind of job. A MicroVM is a small virtual machine with its own disk and its own memory. You build an image once, and you can start as many copies as you need.

Classic Lambda functions are built to handle an event and finish. A MicroVM keeps its state. You can connect to it, suspend it, and resume it later.

That matters for AI, because an agent often needs a workspace that lasts longer than one request, and that you can throw away when something goes wrong.

So we're going to do the thing you should never do, and see what survives.

Let's practice hands on with a quick demo in KodeKloud Lab—your personal practice playground, where you learn by practicing and learn by doing, just like this.

## Closing

So we ran a destructive command inside one Lambda MicroVM, while a second one from the same image carried on. If your agent runs code, give it a place where being wrong is cheap.

If you'd like to go deeper, do check out our detailed AWS courses on KodeKloud, where you can practise these topics with hands-on labs. Visit kodekloud.com to explore the courses and start learning by doing.

Now tell me in the comment box: what's the worst command you've ever run by accident? Be honest, we've all got one.

Thanks for watching, and I'll see you in the next video.
