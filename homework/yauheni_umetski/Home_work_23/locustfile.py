from locust import task, HttpUser
import random


class ObjectApi(HttpUser):

    @task(1)
    def get_objects(self):
        self.client.get(
            '/object'
        )

    @task(3)
    def get_object(self):
        self.client.get(
            f'/object/{random.randint(1,10)}'
        )

    @task(1)
    def post_object(self):
        self.client.post(
            f'/object/{random.randint(1,10)}',
            json={
                "data": {
                    "color": random.choice(["red", "green", "blue"]),
                    "size": random.randint(1, 10),
                },
                "name": random.choice(['first', 'second', 'third']),
            }
        )
