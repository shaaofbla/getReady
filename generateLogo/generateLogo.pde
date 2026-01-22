
void setup() {
  size(400, 400);
  int logoWidth = 350;
  int logoHeight = 350;
  int margin = 25;
  color fillColor = color(249, 65, 68);
  color textBgColor = color(255,255,255);
  PGraphics logo = createGraphics(400, 400);
  logo.beginDraw();

  logo.background(textBgColor);
  logo.stroke(fillColor);
  logo.noFill();
  logo.strokeCap(ROUND);
  logo.strokeJoin(ROUND);

  logo.strokeWeight(10);
  logo.circle(logoWidth/2+margin, logoHeight/2+margin, logoWidth);
  // vertikale linie
  logo.line(logoWidth/2+margin, margin+5, logoHeight/2+margin, logoHeight+margin-5);
  // vertikale linie
  logo.line(margin+5, logoHeight/2+margin, logoWidth+margin-5, logoHeight/2+margin);


  // Bezierkurven Vertikal von P1 zu P2 mit sich gegenüberliegenden Kontrollpunkten

  float p1x = logoWidth/2 + margin;
  float p1y = margin+2;
  float p2x = logoWidth/2 + margin;
  float p2y = logoHeight + margin-2;
  float p3xRight = width+margin;
  float p3yRight = logoHeight/2 + margin;
  float p3xLeft = -margin;
  float p3yLeft = logoHeight/2 + margin;
  
  // Kurve nach rechts
  logo.beginShape();
  logo.vertex(p1x, p1y);
  logo.quadraticVertex(p3xRight, p3yRight, p2x, p2y);
  logo.endShape();
  
  // Kurve nach links
  logo.beginShape();
  logo.vertex(p1x, p1y);
  logo.quadraticVertex(p3xLeft, p3yLeft, p2x, p2y);
  logo.endShape();
  
  // Diagonale Kurve von oben-links zu oben-rechts
  float p1xDiag = 3*margin;
  float p1yDiag = 3*margin+10;
  float p2xDiag = 400 - 3*margin;
  float p2yDiag = 3*margin+10;
  float p3xDiag = 200;
  float p3yDiag = 200-50;
  
  logo.beginShape();
  logo.vertex(p1xDiag, p1yDiag);
  logo.quadraticVertex(p3xDiag, p3yDiag, p2xDiag, p2yDiag);
  logo.endShape();  
  
  // Kurve unten (von unten-links zu oben-rechts) - mit Fill
  float p1xDiagBottom = 3*margin;
  float p1yDiagBottom = 400 - 3*margin-10;
  float p2xDiagBottom = 400 - 3*margin;
  float p2yDiagBottom = 400-3*margin-10;
  
  logo.fill(fillColor);
  logo.beginShape();
  logo.vertex(p1xDiagBottom, p1yDiagBottom);
  logo.quadraticVertex(p3xDiag, p3yDiag+30, p2xDiagBottom, p2yDiagBottom);
  logo.endShape();

  p1xDiagBottom = 3*margin;
  p1yDiagBottom = 400 - 3*margin-10;
  p2xDiagBottom = 400 - 3*margin;
  p2yDiagBottom = 400-3*margin-10;
  p3xDiag = 200;
  p3yDiag = 430;
  
  //logo.fill(25,25,25,200);
  logo.beginShape();
  logo.vertex(p1xDiagBottom, p1yDiagBottom);
  logo.quadraticVertex(p3xDiag, p3yDiag, p2xDiagBottom, p2yDiagBottom);
  logo.endShape();

  logo.noFill();
  logo.endDraw();
  
  // Logo ohne Text speichern
  PImage logoNoText = logo.get();
  logoNoText.loadPixels();
  for (int i = 0; i < logoNoText.pixels.length; i++) {
    color c = logoNoText.pixels[i];
    if (red(c) > 250 && green(c) > 250 && blue(c) > 250) {
      logoNoText.pixels[i] = color(255, 255, 255, 0);
    }
  }
  logoNoText.updatePixels();
  logoNoText.save("logo_notext_400x400.png");
  
  // Resize ohne Text
  int[] sizes = {16, 32, 64};
  for (int size : sizes) {
    PImage resized = logoNoText.copy();
    resized.resize(size, size);
    resized.save("logo_notext_" + size + "x" + size + ".png");
  }
  println("✓ Logo ohne Text gespeichert");
  
  // Jetzt Text hinzufügen für Version mit Text
  logo.beginDraw();
  logo.fill(textBgColor);
  logo.textAlign(CENTER, CENTER);
  PFont font = createFont("Avenir-Bold", 50);
  logo.textFont(font, 170);
  logo.text("L", 180, 220);
  logo.text("A", 233, 300);
  logo.endDraw();
  
  // Alle weißen Pixel transparent machen
  PImage baseLogo = logo.get();
  baseLogo.loadPixels();
  for (int i = 0; i < baseLogo.pixels.length; i++) {
    color c = baseLogo.pixels[i];
    // Wenn Pixel weiß (oder fast weiß), mache transparent
    if (red(c) > 250 && green(c) > 250 && blue(c) > 250) {
      baseLogo.pixels[i] = color(255, 255, 255, 0);
    }
  }
  baseLogo.updatePixels();
  baseLogo.save("logo_400x400.png");
  
  // Resize für verschiedene Größen mit Text
  for (int size : sizes) {
    PImage resized = baseLogo.copy();
    resized.resize(size, size);
    resized.save("logo_" + size + "x" + size + ".png");
  }
  
  println("✓ Logos mit und ohne Text gespeichert");
  exit();
}