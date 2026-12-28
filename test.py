from bigram import train, tokenize, generate

text = (
    "the wind moved across the valley before dawn and woke the birds in the tall pines "
    "along the river bank deer grazed in quiet pairs while mist drifted over the cold water "
    "a lone hiker followed the narrow trail up the ridge to watch the first light touch the snow "
    "below the ridge smoke rose from small cabins where fires had burned all night "
    "the valley held many stories of seasons turning from frost to green grass and back to frost again "
    "in the harbor boats rocked against wooden piers as fishermen checked their nets "
    "gulls called above the docks and salt spray drifted across the slick boards "
    "the captain watched the horizon for signs of squalls before leaving the cove "
    "out on the open sea waves rose and fell in steady rhythms that carried the hull past dark reefs "
    "by dusk the fleet returned with silver catch and lanterns lit the quay "
    "inside the old library rows of books lined tall oak shelves from floor to ceiling "
    "dust motes floated in shafts of afternoon sun that crossed the reading tables "
    "a student turned brittle pages searching for notes on early maps and trade routes "
    "clocks ticked softly in the corner while rain tapped against leaded glass "
    "when evening arrived lamps glowed warm and amber over open notebooks "
    "across the desert dunes shifted under dry gusts that carved ridges into warm sand "
    "lizards darted between thorny shrubs seeking shade beneath flat stones "
    "at night the sky opened into thousands of stars with no city glow to hide them "
    "travelers gathered around low embers to share bread tea and stories of distant oases "
    "before sunrise cold air settled over the basin and silence returned "
    "in the city streets trams rattled along steel rails as commuters hurried toward stations "
    "bakeries sent sweet steam into the morning air and vendors stacked bright fruit in crates "
    "above the avenues cranes swung beams across unfinished towers of glass and steel "
    "parks offered brief relief where benches sat beneath maples and pigeons gathered for crumbs "
    "when night fell neon signs reflected on wet asphalt after brief showers "
    "high on the mountain pass snow packed hard against cairns that marked the old route "
    "a fox paused near the timberline listening for mice beneath the dry brush "
    "meltwater tumbled down granite ledges and fed the clear pools at the base "
    "clouds gathered around the peaks and turned the late afternoon sky slate gray "
    "campers tightened their guy lines before the first cold gusts swept the basin "
    "along the canal barges moved slowly past stone locks and weeping willows "
    "lock keepers swung heavy gates shut as water leveled between the upper and lower reaches "
    "cyclists rode the towpath under dappled shade while dragonflies skimmed the reeds "
    "herons stood motionless in shallow coves waiting for minnows to drift past "
    "at twilight frogs began a steady chorus from the marshes behind the embankment "
    "inside the workshop shavings curled around planes as carpenters fitted cedar joints "
    "brass tools hung in neat rows above a scarred bench lit by a green glass lamp "
    "the scent of linseed oil and pine resin filled the quiet room "
    "a potter centered wet clay on the wheel and pulled the walls upward with steady hands "
    "kiln bricks stayed warm long after the glaze cooled into deep blue and iron speckles "
    "on the plateau wind swept across short grass and bent the wild sage toward the east "
    "hawks rode rising thermals in wide circles without a single beat of their wings "
    "distant mesas glowed copper as the sun sank behind the western rim "
    "coyotes answered one another from dry washes while the first planets appeared "
    "by midnight the air grew sharp and frost silvered the rims of empty troughs "
    "at the market stalls merchants folded canvas awnings as bells chimed the hour "
    "spices sat in brass bowls beside sacks of roasted coffee and dried figs "
    "children chased stray ribbons across the plaza while musicians tuned their strings "
    "warm bread changed hands wrapped in brown paper before the crowds thinned out "
    "street sweepers cleared the cobbles as moonlight washed the empty square"
)


tokens = tokenize(text)
matrix, vocabulary = train(tokens)
steps = int(input("Enter no of words to generate - "))

if( steps > 0):
    print(generate(matrix, vocabulary, steps))
else:
    print("Invalid chosen value")