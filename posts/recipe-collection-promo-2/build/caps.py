import json,re
SHA='d3b0e00ec08bc5c72995a8f4684232870adcb012'
R=f'https://raw.githubusercontent.com/jimclovers/clovers-media/{SHA}/posts/recipe-collection-promo-2'
def url(src,k): return f'https://cloversgarden.com/pages/recipe-collection?utm_source={src}&utm_medium=social&utm_campaign=recipe_signup&utm_content={k}'
P={
'e':dict(date='2026-12-19',pin='2026-12-20',board="534450749469308082",tt="12 new garden recipes, free",
 tags_ig="#holidayrecipes #christmasrecipes #herbgarden #growyourown #cloversgarden",tags_tt="#holidayrecipes #christmasrecipes #herbgarden #recipe #cloversgarden",
 body="""Our free recipe collection just grew from 25 recipes to 37.

New this week: a Christmas tree cheese board, holiday baked ziti, strawberry Santa hats, fresh peppermint whipped cream, a cranberry habanero glaze, rajas con crema and red and green stuffed peppers. Plus four quick dill pickle recipes for when the garden comes back.

Every recipe fits on one phone screen and ends with a tip for growing the plant behind it.

Quick tip: soft herbs like parsley, mint and basil go in at the very end, because heat fades their flavor fast. Woody herbs like rosemary and thyme can handle a long roast.""",
 alt=["12 new recipes in the free Clovers Holiday Recipe Collection","Peppermint whipped cream and cranberry habanero glaze recipe pages","List of new recipes in the free collection and how to get it"],
 pint="12 New Holiday Recipes From the Garden (Free Collection)",
 pind="A Christmas tree cheese board, holiday baked ziti, strawberry Santa hats, peppermint whipped cream and more. 37 garden recipes in the free Clovers Holiday Recipe Collection, each with a tip for growing the plant behind it."),
'g':dict(date='2027-01-04',pin='2027-01-05',board="534450749468415813",tt="Eat more from your garden in 2027",
 tags_ig="#growyourown #kitchengarden #healthyrecipes #vegetablegarden #cloversgarden",tags_tt="#growyourown #kitchengarden #healthyrecipes #gardentok #cloversgarden",
 body="""New year, more meals from your own backyard.

If eating more fresh food is on your list for 2027, start with what you'll grow. Every recipe in the free Clovers Holiday Recipe Collection ends with a grow-your-own tip and names the plant behind it, so your recipe box doubles as a spring planting list.

Black-eyed pea Texas caviar with cilantro. Fennel and orange salad. Red and green stuffed peppers. Roasted red pepper dip. Dilly cherry tomatoes. And 32 more.

Quick tip: pick herbs in the morning, once the dew has dried. Their flavor oils are strongest then, before the afternoon heat.""",
 alt=["Fresh garden recipe pages from the free Clovers recipe collection","Roasted Red Pepper Dip and Texas Caviar pages with grow-your-own tips","List of fresh recipes in the free collection and how to get it"],
 pint="Fresh Garden Recipes to Grow in 2027 (Free Collection)",
 pind="Texas caviar, fennel and orange salad, stuffed peppers, red pepper dip and dilly cherry tomatoes. Every recipe in the free Clovers recipe collection names the plant to grow, so it doubles as a spring planting list."),
'f':dict(date='2027-01-10',pin='2027-01-11',board="534450749468415813",tt="Dill pickles without a canner",
 tags_ig="#picklerecipe #dillpickles #growyourown #kitchengarden #cloversgarden",tags_tt="#pickles #dillpickles #growyourown #gardentok #cloversgarden",
 body="""You don't need a canner to make dill pickles.

Fridge pickles take about 15 minutes of work: pack a clean jar with cucumber spears, fresh dill, garlic and spices, pour in hot brine, let it cool and put it in the fridge. They're ready in a day or two and keep for about two weeks.

The free Clovers Holiday Recipe Collection has four of them: classic dill pickles, pickled cucamelons, dilly cherry tomatoes and dill pickled pepper rings.

Quick tip: trim a thin slice off the blossom end of each cucumber. That end holds an enzyme that can soften pickles, so trimming it keeps them crunchy.""",
 alt=["Four quick fridge pickle recipe pages from the free Clovers collection","Dill pickled pepper rings and classic dill pickles recipe pages","List of pickle recipes in the free collection and how to get it"],
 pint="4 Quick Fridge Pickles, No Canning (Free Recipes)",
 pind="Classic dill pickles, pickled cucamelons, dilly cherry tomatoes and dill pickled pepper rings, ready in a day or two from your fridge. Free in the Clovers recipe collection, with tips for growing cucumbers, dill and peppers."),
}
SAVE={'e':"Which new one are you making first? Tell us in the comments, and send this to whoever's cooking this year.",
      'g':"Save this for spring planting, and tell us in the comments: what are you growing more of this year?",
      'f':"Save this for cucumber season, and tell us in the comments: classic dills or cucamelons?"}
base=lambda dt:{"publicationDate":{"dateTime":dt,"timezone":"America/Chicago"},"draft":True,"autoPublish":True,"shortener":False,"firstCommentText":"","descendants":[],"hasNotReadNotes":False}
calls=[]
for k,v in P.items():
    m=[f'{R}/{k}/{i}.jpg' for i in (1,2,3)]; d=v['date']
    i=base(d+"T14:00:00"); i.update(providers=[{"network":"instagram"}],media=m,mediaAltText=v['alt'],instagramData={"type":"POST","isAiGenerated":False},
      smartLinkData={"targetUrl":url('instagram','carousel_'+k),"ids":[177478]},
      text=v['body']+"\n\nGet the free collection: tap the link in our bio.\n\n"+SAVE[k]+"\n\n"+v['tags_ig'])
    calls.append(('ig_'+k,d+"T14:00:00-06:00",i))
    i=base(d+"T14:00:00"); i.update(providers=[{"network":"facebook"}],media=m,mediaAltText=v['alt'],facebookData={"type":"POST"},
      text=v['body']+"\n\nGet the free collection here: "+url('facebook','carousel_'+k)+"\n\n"+SAVE[k])
    calls.append(('fb_'+k,d+"T14:00:00-06:00",i))
    i=base(d+"T14:30:00"); i.update(providers=[{"network":"tiktok"}],media=[f'{R}/{k}/tt{n}.jpg' for n in (1,2,3)],
      tiktokData={"privacyOption":"PUBLIC_TO_EVERYONE","commercialContentOwnBrand":True,"title":v['tt'],"autoAddMusic":True,"photoCoverIndex":0,"isAigc":False},
      text=v['body']+"\n\nGet it free at cloversgarden.com/recipebook\n\n"+SAVE[k]+" "+v['tags_tt'])
    calls.append(('tt_'+k,d+"T14:30:00-06:00",i))
    i=base(v['pin']+"T14:00:00"); i.update(providers=[{"network":"pinterest"}],media=[f'{R}/{k}/pin.jpg'],mediaAltText=[v['pint']],
      pinterestData={"boardId":v['board'],"pinTitle":v['pint'],"pinLink":url('pinterest','pin_'+k),"pinNewFormat":False,"isAiGenerated":False,"isAiGeneratedPerson":False},text=v['pind'])
    calls.append(('pin_'+k,v['pin']+"T14:00:00-06:00",i))
for k,_,i in calls:
    assert '—' not in i['text'] and '–' not in i['text'] and not re.search(r'secret|free gift|snow|order now|in stock|ships now|amazon|\bAI\b',i['text'],re.I),k
    assert len(i['pinterestData']['pinTitle'])<=100 if 'pinterestData' in i else True
json.dump(calls,open('/tmp/rcb/calls.json','w'),indent=1)
for k,d,i in calls: print(k,d); print(json.dumps(i,ensure_ascii=False)); print()
