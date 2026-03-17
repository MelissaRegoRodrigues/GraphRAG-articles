from neo4j import GraphDatabase
import os

class Neo4jManager:
    def __init__(self):
        uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
        user = os.getenv("NEO4J_USER", "neo4j")
        password = os.getenv("NEO4J_PASSWORD") or "password"
        self.driver = GraphDatabase.driver(uri, auth=(user, password))
 
    def close(self):
        self.driver.close()

    def save_article_and_graph(self, article, entities):
        with self.driver.session() as session:
            session.execute_write(self._save, article, entities)

    @staticmethod
    def _save(tx, article, entities):
        # Create Article node
        tx.run("""
            MERGE (a:Article {title: $title})
            SET a.abstract = $abstract, 
               a.introduction = $introduction, 
               a.method = $method, 
               a.discussion = $discussion, 
               a.results = $results,
               a.year = $year,
               a.source = $source
        """, title=article.title, abstract=article.abstract, 
        introduction=article.introduction, method=article.method,
        discussion=article.discussion, results=article.results,
        year=entities.year, source=entities.source)

        # Authors
        for author in entities.authors:
            tx.run("""
                MERGE (p:Author {name: $name})
                MERGE (a:Article {title: $title})
                MERGE (p)-[:AUTHORED]->(a)
            """, name=author, title=article.title)


        # Frameworks
        for f in entities.frameworks:
            tx.run("""
                MERGE (f:Framework {name: $name})
                MERGE (a:Article {title: $title})
                MERGE (a)-[:USES_FRAMEWORK]->(f)
            """, name=f, title=article.title)

        # Countries
        for c in entities.countries:
            tx.run("""
                MERGE (c:Country {name: $name})
                MERGE (a:Article {title: $title})
                MERGE (a)-[:CONDUCTED_IN]->(c)
            """, name=c, title=article.title)

        # Game Theory Approaches
        for g in entities.game_theory_approaches:
            tx.run("""
                MERGE (g:GameTheoryApproach {name: $name})
                MERGE (a:Article {title: $title})
                MERGE (a)-[:APPLIES]->(g)
            """, name=g, title=article.title)

        # Heterogenic Clients
        for h in entities.heterogenic_clients:
            tx.run("""
                MERGE (h:HeterogeneicClient {type: $type})
                MERGE (a:Article {title: $title})
                MERGE (a)-[:INVOLVES_CLIENT]->(h)
            """, type=h, title=article.title)
