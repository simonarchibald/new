# TITLE: The Dairy at Billings Bridge
# AUTHOR: Simon Archibald

VAR cheeses = 0
VAR butter = 0
VAR tired = 0

-> dawn

=== dawn ===
June 1851. Gloucester Township, south of the Rideau River.

You are one of the women who work in the dairy on the Billings farm. Fifty-six cows are waiting to be milked, and the sun is not up yet.

Sally Billings is already in the stone dairy house. She runs the dairy with her sister Sabra, and she does not like to wait.

* [Go straight to the barn]
    You take two pails and go out to the barn. The milking takes most of the morning.
    ~ tired += 1
    -> dairy_house
* [Eat something first in the kitchen]
    You eat bread and salt pork standing up. Sally sees you come in late and says nothing, which is worse.
    -> dairy_house

=== dairy_house ===
The milk is carried into the dairy house, where it stays cool. There is enough milk today for cheese or for butter, but not enough time for both.

* [Set the milk for cheese]
    You warm the milk, add the rennet, and cut the curd. The curd is pressed into a mould, and it will sit for weeks before it can be sold.
    ~ cheeses += 1
    -> noon
* [Skim the cream and churn butter]
    You skim the cream and churn until your arms ache. The butter is salted and packed into a crock.
    ~ butter += 1
    ~ tired += 1
    -> noon

=== noon ===
At noon the hired men come in from the fields to eat, and someone has to feed them.

{tired >= 2: Your arms are still shaking from the milking and the churn.}

* [Help in the kitchen]
    You carry out bowls of potatoes and pork. Nobody thanks you, and nobody expected you to be thanked.
    ~ tired += 1
    -> afternoon
* [Stay in the dairy and turn the cheeses]
    The cheeses on the shelves have to be turned and rubbed with salt every day, or they spoil.
    ~ cheeses += 1
    -> afternoon

=== afternoon ===
Sabra comes into the dairy. Tomorrow is market day in Bytown, and she will take the dairy goods across the bridge to sell.

"What is ready?" she asks.

{cheeses > 0: You show her the cheeses on the shelf.}
{butter > 0: You show her the crock of butter.}

* [Ask to go to the market with her]
    -> market
* [Stay behind and finish the work]
    -> evening

=== market ===
Sabra shakes her head. "Sally needs you here."

You did not expect a different answer. The Billings sisters sell at the Bytown market. The women who make what they sell stay on the farm.

-> evening

=== evening ===
{tired >= 2: By evening you can hardly lift the last pail.}

On the way back from the dairy you pass the small burying ground on the hill. Some of the settlers of the township are buried there.

This dairy will make thousands of pounds of cheese and butter this year. The cheese will be sold under the Billings name, and nobody will write down who made it.

* [Stop and read the stones]
    The names on the stones belong to the families who own land here. You do not know if there will ever be a stone with your name on it.
    -> END
* [Go to bed]
    You have to be up before the sun again tomorrow.
    -> END
