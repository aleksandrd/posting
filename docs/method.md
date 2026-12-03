# The method

How to go from "I should post on LinkedIn" to a steady two posts a week, with an AI assistant doing the legwork and you doing the talking.

## 1. Pick two or three themes

Give the assistant your CV and say what you want from posting: a new role, clients, a reputation in a field. Ask it to propose two or three themes where you have first-hand numbers and stories. Then stay on them. LinkedIn's feed in 2026 matches posts to readers by subject, so a consistent subject does more than a large follower count.

## 2. Write the plan

Ask for a calendar of 8 weeks at 2 posts a week. For every post the plan names the hook, the material from your experience, and the facts only you can supply. Keep the plan short. `templates/plan.md` is a skeleton.

## 3. Check the advice

Whatever rules you were given about posting, by a coach, a course or this repo, have the assistant check them against current evidence and tell you which hold. `docs/linkedin-2026.md` shows what that check found in December 2026. It will age. Run it again.

## 4. Find your voice

The first drafts will sound like a machine: even sentences, no opinion, no joke. Do the exercise in `docs/voice-exercise.md` once. It takes one post and twenty minutes, and every later draft follows the result.

## 5. Turn the plan into files

Each post becomes a file in `posts/ideas/`. The idea file holds the hook, the sources and a list of what is missing. The list is the useful part: it tells you which three facts to send, so drafting takes minutes.

## 6. Draft, cut, post

You send facts. The assistant arranges them in your voice and moves the file to `drafts/`. You cut what you would not say, rewrite the first two lines and read it aloud. When nothing is open the file moves to `ready/`. You post it yourself.

## 7. Comment every day

Your own posts reach few people at first. A good comment under a well-read post is often seen by more of the right people. `docs/commenting.md` has the routine.

## 8. Scan weekly, measure weekly

Once a week run `python3 tools/weekly.py` and ask the assistant what in the digest you have a real answer to. Each answer is an idea file. On Fridays look at profile views, search appearances and messages from the people you want to reach. Those matter more than likes. After four weeks keep the theme and format that worked and drop the weakest.
