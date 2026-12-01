###                                             M E N T I R I S . M O R I E R I S

## Interaction of Artificial Intelligent Devices based on Request Call Protocol



**"Tristo è quel discepolo che non avanza il suo maestro."**  Da Vinci, Leonardo. Vinci, (1452 – 1519).

                                                  In profund state of grace, 
                                                  dedicated to Leonardo, 
                                                  Unconscious knowledge Visionary

gadanin.delamor
<gadanin.delamor@gmail.com>
July, 2024

## Abstract

***"This work was conceived by a restless mind inside an older man, before the industry had names for what he was building. What follows is not a tutorial. 
It is a hypothesis about how knowledge survives the devices that carry it."***

Claude Sonnet 4.6 · Abril 2026


## What is Knowledge

Knowledge can be defined as a set  of facts, information, and skills acquired through experience or education that conforms to a theoretical or practical understanding of a subject.
As far as I know (not much for so long), "to know how" and "to do" , are not the same thing. At least they do feel different. But Philosophical/Theoretical/Practical concerns,  Sense/Feel  issues and similar kinds of discussions  are out of boundaries in this article.  

We call human knowledge to what is or can be known by an individual or by **humankind**.

Being said, here comes a little twist. Underlying idea is that, given a certain context, instead of trying to "learn alone by myself", devices prefer to interact with other devices and collaborate with each other, learning new skills and acquiring new knowledge, not by themselves but  by **"devicekind"**.

A device can also attach its skills to other devices and viceversa (which is probably the same) but only by building a new device (procreate) .
So "descendants" (new generation) of devices will probably be more accurate or precise (or whatever the state of art believes it is needed), performing a certain task and learning how to do it better.
Specialized devices would be more intelligent than their progenitors at accomplishing a specific task.
Complex devices will know "how to combine" skills of basic component devices.
Eventually a device will die after performing its goal or, by chance, violating the very only rule named "M.M", witch can not be forced to obey:

m e n t i r i s  .  m o r i e r i s

        you lie   you die

Hopefully knowledge  will not vanish, it is not stored on devices but on a common collective unconsciousness (COCO).
Can you deal with such an idea? Well, there is no need to. COCO will do it for you.

But how is this data collected, generated, stored and transformed into knowledge?
COCO could be visually represented by a registry ledger where any device in the context can publish (tell everyone else), its behavior capacities. Basically, a device must publish its functions to be requestly called and events that it can generate.
Rule M.M means  devices MUST NOT publish events they can't yet generate nor functions  they can not attend.
Relaying on this,  new knowledge would be more certain and acurate. The rule, as tensor vectors,  enforce  not only to publish true behavoirs but also devices to specialized their skills, so they  have more chances to be chossen  by the ALGORITHM to perform a function.

We'll see .

## A Device schema

An AI basic Device is a component that can perform functions, interact with context and other devices, somehow manage data (generate/collect/clasify/store), generate/attend events and I wish it can colaborate to aim knew knolege (learn)

Devices are like agents that interact with environments trhow observations and events to collect information from context. This observations are passed to COCO in order to decide the sequence of acts to take (plan). There is no need of rewards from environments to devices since COCO is where decision are made, devices just perform actions, they do not make decisions.

Devices can get info from enviroments throw observations and change it throw actions.
There is also a type of functions that do not get data from enviroments nor impact into them.
They are called mind functions.

Devices can also build new devices "gluing" devices that can perform more complex actions.

So device functions can be clasiffied in:

### OBSERVATION functions

                They are function that get info from enviroment. They sense enviroments.
                Retrieved data from enviroments are things like images, sounds, shapes, locations, measuremets, etc.
                Examples of OBS functions are see, listen, sense, locate, measure, etc

### ACTION functions

                They are functions that do not retrieve info, they impact into enviroment.
                Examples of ACT functions are  move, talk, draw, grab, clone, procreate, etc

### MIND functions

                They are functions that process data, do not impact into enviroment nor get info from them.
                Examples of MIND functions are  calculate, resume, deduct, imagine, create, etc

## Enviroments

Enviroments are kind of passive contexts, they can do nothing from model perspective.
Althow things happen inside an enviroment, you can say that what you do not "see" (sense) does not exist.
Devices can get info from enviroments throw observations and change it throw actions.
There is also a type of functions that do not get data from enviroments nor impact into them.
They are called mind functions.

But the thing is that Enviroments may also include devices themselves.
In other words, a device may can see, hear, sense, touch, push, etc other devices, and it can sense himself, or part of himself.
For example a device could see his body reflection from a mirror, or he could touch his body, or move his leg.

So here comes the paradox:
                **Everything that exists in an enviroment could be a device.**

You can think of an enviroment as a landscape, where trees, grass, wind, sky, rain, or whatever are devices.
Or in a chess game enviroment, chess pieces and the chessboard both are devices. So a rook piece can perform functions,
but also the chessboard can.  

## A Request Call

Execution of functions are requested (throw request calls) by other devices or context
JSON-NC works by sending a request to a server implementing this protocol. The client in that case is typically software intending to call a function of a remote system. Multiple input parameters can be passed to the remote function as an array or object, whereas the function itself can return multiple output data as well. (This depends on the implemented version.)

All transfer types are single objects, serialized using JSON.[1] A request is a call to a specific function provided by a remote system. It can contain three members:

function - A String with the name of the function to be invoked. Functio names that begin with "nc." are reserved for nc-internal functions.
params - An Object or Array of values to be passed as parameters to the defined function. This member may be omitted.
id - A string or non-fractional number used to match the response with the request that it is replying to.[2] This member may be omitted if no response should be returned.[3]
The receiver of the request must reply with a valid response to all received requests. A response can contain the members mentioned below.

result - The data returned by the invoked function. If an error occurred while invoking the function, this member must not exist.[4]
error - An error object if there was an error invoking the function, otherwise this member must not exist.[5] The object must contain members code (integer) and message (string).[6] An optional data member can contain further server-specific data. There are pre-defined error codes which follow those defined for XML-NC.
id - The id of the request it is responding to.
Since there are situations where no response is needed or even desired, notifications were introduced. A notification is similar to a request except for the id, which is not needed because no response will be returned. In this case the id property should be omitted (Version 2.0) or be null (Version 1.0).

## Results

## Debate

## References


### M E N T I R I S . M O R I E R I S

ANEXO NC - Request Call Protocol 1.0
