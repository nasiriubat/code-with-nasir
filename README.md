# CI/CD for beginners

The code from the Code with Nasir video "CI/CD for beginners". This branch was built by Claude for the channel.

- `price.js`: one small function, the price after a discount
- `price.test.js`: a test for it, run it with `npm test` (needs Node.js 24)
- `.github/workflows/test.yml`: GitHub runs the test on every push, and the deploy job only starts when the test passes

The deploy job only prints a line here. In your own project, that is where your real deploy command goes.
