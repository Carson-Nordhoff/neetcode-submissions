from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.follows = defaultdict(set)
        self.tweets = defaultdict(list)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        tweet = (self.time, tweetId)
        self.tweets[userId].append(tweet)

        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:

        feed = []
        min_heap = []

        self.follows[userId].add(userId)

        for f in self.follows[userId]:

            if f in self.tweets:

                index = len(self.tweets[f])-1

                cnt, twt = self.tweets[f][index]
                min_heap.append((cnt, twt, f, index-1))

        heapq.heapify(min_heap)

        while min_heap and len(feed) < 10:
            cnt, twt, f, i = heapq.heappop(min_heap)
            feed.append(twt)

            if i >= 0:

                cnt, twt = self.tweets[f][i]
                heapq.heappush(min_heap, (cnt, twt, f, i-1))

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.follows[followerId]:
            self.follows[followerId].remove(followeeId)

        
