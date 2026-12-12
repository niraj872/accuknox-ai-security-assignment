import tempfile, unittest
from pathlib import Path
from unittest.mock import Mock, patch
from task1_books_api_sqlite import fetch_books, save_books, display_books
from task2_student_scores_chart import calculate_averages, create_chart
from task3_csv_sqlite import import_users, display_users

class TestTasks(unittest.TestCase):
    def test_books_api_normalization(self):
        response=Mock()
        response.json.return_value={"docs":[{"title":"One","author_name":["A"],"first_publish_year":2020},{"title":"Two"}]}
        response.raise_for_status.return_value=None
        with patch("task1_books_api_sqlite.requests.get",return_value=response):
            books=fetch_books("test",2)
        self.assertEqual(len(books),2)
        self.assertIsNone(books[1]["author"])
    def test_books_sqlite_deduplicates(self):
        with tempfile.TemporaryDirectory() as d:
            db=Path(d)/"b.db"; book=[{"title":"T","author":"A","publication_year":2021}]
            self.assertEqual(save_books(book,db),1)
            self.assertEqual(save_books(book,db),0)
            self.assertEqual(len(display_books(db)),1)
    def test_average_and_chart(self):
        data=[{"name":"A","scores":{"Math":80,"Science":100}}]
        avg=calculate_averages(data)
        self.assertEqual(avg.iloc[0]["average_score"],90)
        with tempfile.TemporaryDirectory() as d:
            out=create_chart(avg,Path(d)/"plot.png")
            self.assertTrue(out.exists() and out.stat().st_size>0)
    def test_csv_validation_and_duplicates(self):
        with tempfile.TemporaryDirectory() as d:
            csvfile=Path(d)/"u.csv"; db=Path(d)/"u.db"
            csvfile.write_text("name,email\nA, A@EXAMPLE.COM\nBad,nope\n,blank@example.com\nA,a@example.com\n")
            inserted,skipped=import_users(csvfile,db)
            self.assertEqual((inserted,skipped),(1,3))
            self.assertEqual(display_users(db)[0][2],"a@example.com")
if __name__=="__main__": unittest.main()
