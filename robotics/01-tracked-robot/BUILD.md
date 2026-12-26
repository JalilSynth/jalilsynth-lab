# Build the robot

A robot about 167 mm long, 114 mm wide and 205 mm tall. It has two tracks with real links, a rubber band for a motor, a head that turns as it drives, and two arms you can pose.

> **This design hasn't been printed or tested.** Ask someone with experience to check it before you use it.
> It isn't for children under 3: it has small parts that can be swallowed. An adult cuts the filament, glues and checks it. Everyone nearby wears safety glasses while cutting.

![The inside of the robot: the rubber band runs from a post at the front to the rear axle](images/inside.jpg)

## What you need

| What | How much |
|---|---|
| PETG, 1.75 mm | about 335 g (chassis, tracks, wheels, axles, neck and arms) |
| PLA or PETG, 1.75 mm | about 125 g (body, head and the pins) |
| Rubber bands | two of 80 x 1.6 mm, or one of 90 x 3 mm, plus a small one for the head |
| Plastic glue | a few drops |
| Black permanent marker | for the eyes |

Tools: flush cutters, needle-nose pliers, a ruler, a file or sandpaper, and safety glasses.

## Print a test first

Print `print/TEST-FIRST.stl`: 4 track links, 1 axle and 1 sprocket. Push a piece of filament through the hinge with your fingers. The link should swing under its own weight.

If it's tight, the hole needs to be bigger than its 2.3 mm. If it's loose, smaller. Upload `source/eslabon.part` to Claude 3D Builds and ask for that size.

## Print the parts

The three `print/plate-*.3mf` files hold the whole set on 256 x 256 mm beds. To print each part in its own color, use `print/parts/`. The files are already lying the right way up.

| Part | How many | Material | Walls and infill | Color in the pictures |
|---|---|---|---|---|
| chassis | 1 | PETG | 4 walls, 20 % | green |
| body | 1 | PLA or PETG | 2 walls, 10 % | green |
| neck | 1 | PETG | 4 walls, 40 % | coral |
| head | 1 | PLA or PETG | 3 walls, 10 %, 0.16 mm layers | cream |
| axle | 6 | PETG | 4 walls, 60 % | cream |
| sprocket | 2 | PETG | 4 walls, 40 % | coral |
| road-wheel | 6 | PETG | 3 walls, 15 % | green |
| idler-wheel | 2 | PETG | 3 walls, 15 % | green |
| tension-bushing | 2 | PETG | 4 walls, 60 % | coral |
| upper-arm | 2 | PETG | 4 walls, 40 % | coral |
| forearm | 2 | PETG | 4 walls, 40 % | cream |
| track-link | 44 | PETG | 3 walls, 40 % | black |

It's designed to print without supports.

## Put it together

1. **Cut the filament.** 44 pieces of 26 mm for the tracks, 15 of 13 mm and 1 of 22 mm. Straighten them and round the ends with the file. Point the cutters into a box, because the bits jump.
2. **Push in the two tension bushings** from the outside. Point both marks to the back: that is the loosest position.
3. **Slide in the three low axles.**
4. **Wind the small rubber band** on the middle axle, against the wall, about 3 mm wide. It should stand 1 mm taller than the axle. This band turns the head.
5. **Slide in the drive axle and the front axle.** The drive axle goes at the back, in the high hole, with its off-center hole on the same side as the post. The front axle goes through both bushings.
6. **Put on the six road wheels.** The flat side of the hole matches the flat side of the axle, and the hub faces the chassis.
7. **Put on the idler wheels at the front and the sprockets at the back.** The flat sides line up the teeth of the two sprockets.
8. **Lock the wheels.** Push a 13 mm pin into each hole, from the round side of the axle, until it wedges. Add a drop of glue where it goes in. Pull every wheel: none should come off.
9. **Make the two tracks.** Join 22 links per track with the 26 mm pins. Push each pin with the pliers until it wedges in the closed side and sits flush. Put a drop of glue only at the entrance. The hinge must keep turning.
10. **Close and tighten the tracks.** Wrap each track around the wheels with its guides facing in, and push in the last pin with the closed side facing out. Press the middle of the top run: it should give 3 to 6 mm. To tighten it, take off the idler wheel and turn both bushings by the same amount, one side of the octagon at a time. When it's right, glue the last pin and the idler wheels.
11. **Stand the neck up** with its disc resting on the small rubber band.
12. **Hook the drive band.** Push a 13 mm pin into the off-center hole of the drive axle. Loop the band around the groove of the post and over that pin.
13. **Lower the body.** The neck comes out of the top and the two tabs go through the deck. Push a 13 mm pin through each tab. Don't glue these two: this is where you open it to change the band.
14. **Put on the arms.** The axle goes in with its flat side down. The shoulders grip by themselves, and the elbows snap on: push straight.
15. **Paint the eyes and put on the head.** Paint the flat bottom of each eye black. Set the head on the neck and lock it from the back with the 22 mm pin and a drop of glue.

## Make it go

Pull every pin, wheel and arm. If something is loose, don't use it.

Press down gently and roll it backwards about 50 cm. That's 4 turns of the drive axle, and no more than 4. Let it go on the floor. Keep fingers away from the tracks, and store it unwound.

## Does it see you?

No. The face is hollow, like the inside of a mask, and your brain insists on reading it as a normal face. From a few meters away, with even light and one eye closed, it seems to follow you. In the computer images it works up to about 25° to each side. It's an optical illusion: this robot has no camera and no sensors.
