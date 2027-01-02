class Solution:
    def checkStraightLine(self, coordinates: list[list[int]]) -> bool:

        startx,starty=coordinates[0][0], coordinates[0][1]
        finishx,finishy=coordinates[-1][0], coordinates[-1][1]
        linetype=None
        if startx==finishx:
            linetype="hor"
        elif starty==finishy:
            linetype="ver"
        else:
            slope=(finishy-starty)/(finishx-startx)
        prevx,prevy=startx,starty
        for coordinate in coordinates[1:]:
            if linetype=="hor":
                if prevx!=coordinate[0]:
                    return False
                
            elif  linetype=="ver":
                if prevy!=coordinate[1]:
                    return False
            else:
                if (coordinate[0]-startx)==0 or slope!=((coordinate[1]-starty)/(coordinate[0]-startx)):
                    return False
            prevx,prevy=coordinate[0],coordinate[1]
        return True

        