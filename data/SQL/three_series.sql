INSERT INTO public.series
("name", photo, rating, status, review)
VALUES
('Наруто','https://media.myshows.me/shows/760/3/e8/3e8e697187b0fdb49941ecf22db5b9b3.jpg',9,'watching','Отличный сериал'),
('Мандалорец','https://media.myshows.me/shows/760/6/61/66124cb92abfa1ae993d66f2e80463fc.jpg',7,'watched','Эпично'),
('Союз спасения. Время гнева','https://media.myshows.me/shows/760/c/64/c6463ee65ae3aeaf071af0f502befc04.jpg',8,'will_watch','Интересный сюжет')
RETURNING id,name,photo,rating,status,review;