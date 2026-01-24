
void setup() {
  size(400, 400);
  
  // Kategorische Farbpalette
  String[] colorNames = {"blue", "orange", "red", "teal", "green", "yellow", "purple", "pink"};
  color[] colors = {
    color(78, 121, 167),   // #4E79A7 - Blau
    color(242, 142, 43),   // #F28E2B - Orange
    color(225, 87, 89),    // #E15759 - Rot
    color(118, 183, 178),  // #76B7B2 - Türkis
    color(89, 161, 79),    // #59A14F - Grün
    color(237, 201, 72),   // #EDC948 - Gelb
    color(176, 122, 161),  // #B07AA1 - Lila
    color(255, 157, 167)   // #FF9DA7 - Rosa
  };
  
  // Generiere Logo für jede Farbe
  for (int i = 0; i < colors.length; i++) {
    generateLogo(colors[i], colorNames[i]);
  }
  
  println("✓ Alle Logos generiert!");
  exit();
}

void generateLogo(color fillColor, String colorName) {
  int logoWidth = 350;
  int logoHeight = 350;
  int margin = 25;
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
  // horizontale linie
  logo.line(margin+5, logoHeight/2+margin, logoWidth+margin-5, logoHeight/2+margin);


  // Bezierkurven Vertikal von P1 zu P2 mit sich gegenüberliegenden Kontrollpunkten

  float p1x = logoWidth/2 + margin;
  float p1y = margin+2;
  float p2x = logoWidth/2 + margin;
  float p2y = logoHeight + margin-2;
  float p3xRight = 400+margin;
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
  
  logo.beginShape();
  logo.vertex(p1xDiagBottom, p1yDiagBottom);
  logo.quadraticVertex(p3xDiag, p3yDiag, p2xDiagBottom, p2yDiagBottom);
  logo.endShape();

  logo.noFill();
  
  // Text hinzufügen
  logo.fill(textBgColor);
  logo.textAlign(CENTER, CENTER);
  PFont font = createFont("Avenir-Bold", 50);
  logo.textFont(font, 170);
  logo.text("L", 180, 220);
  logo.text("A", 233, 300);
  logo.endDraw();

  // Weiße Pixel transparent machen
  logo.loadPixels();
  for (int i = 0; i < logo.pixels.length; i++) {
    color c = logo.pixels[i];
    if (red(c) > 250 && green(c) > 250 && blue(c) > 250) {
      logo.pixels[i] = color(255, 255, 255, 0);
    }
  }
  logo.updatePixels();
  logo.save("logo_" + colorName + "_400x400.png");
  
  // Resize mit Text
  int[] sizes = {16, 32, 64};
  for (int size : sizes) {
    PImage resized = logo.get();
    resized.resize(size, size);
    resized.save("logo_" + colorName + "_" + size + "x" + size + ".png");
  }
  
  // Logo ohne Text erstellen
  PGraphics logoNoText = createGraphics(400, 400);
  logoNoText.beginDraw();
  logoNoText.background(textBgColor);
  logoNoText.stroke(fillColor);
  logoNoText.noFill();
  logoNoText.strokeCap(ROUND);
  logoNoText.strokeJoin(ROUND);
  logoNoText.strokeWeight(10);
  logoNoText.circle(350/2+25, 350/2+25, 350);
  logoNoText.line(350/2+25, 25+5, 350/2+25, 350+25-5);
  logoNoText.line(25+5, 350/2+25, 350+25-5, 350/2+25);
  
  float p1x_nt = 350/2 + 25;
  float p1y_nt = 25+2;
  float p2x_nt = 350/2 + 25;
  float p2y_nt = 350 + 25-2;
  float p3xRight_nt = 400+25;
  float p3yRight_nt = 350/2 + 25;
  float p3xLeft_nt = -25;
  float p3yLeft_nt = 350/2 + 25;
  
  logoNoText.beginShape();
  logoNoText.vertex(p1x_nt, p1y_nt);
  logoNoText.quadraticVertex(p3xRight_nt, p3yRight_nt, p2x_nt, p2y_nt);
  logoNoText.endShape();
  
  logoNoText.beginShape();
  logoNoText.vertex(p1x_nt, p1y_nt);
  logoNoText.quadraticVertex(p3xLeft_nt, p3yLeft_nt, p2x_nt, p2y_nt);
  logoNoText.endShape();
  
  float p1xDiag_nt = 3*25;
  float p1yDiag_nt = 3*25+10;
  float p2xDiag_nt = 400 - 3*25;
  float p2yDiag_nt = 3*25+10;
  float p3xDiag_nt = 200;
  float p3yDiag_nt = 200-50;
  
  logoNoText.beginShape();
  logoNoText.vertex(p1xDiag_nt, p1yDiag_nt);
  logoNoText.quadraticVertex(p3xDiag_nt, p3yDiag_nt, p2xDiag_nt, p2yDiag_nt);
  logoNoText.endShape();
  
  float p1xDiagBottom_nt = 3*25;
  float p1yDiagBottom_nt = 400 - 3*25-10;
  float p2xDiagBottom_nt = 400 - 3*25;
  float p2yDiagBottom_nt = 400-3*25-10;
  
  logoNoText.fill(fillColor);
  logoNoText.beginShape();
  logoNoText.vertex(p1xDiagBottom_nt, p1yDiagBottom_nt);
  logoNoText.quadraticVertex(p3xDiag_nt, p3yDiag_nt+30, p2xDiagBottom_nt, p2yDiagBottom_nt);
  logoNoText.endShape();
  
  p1xDiagBottom_nt = 3*25;
  p1yDiagBottom_nt = 400 - 3*25-10;
  p2xDiagBottom_nt = 400 - 3*25;
  p2yDiagBottom_nt = 400-3*25-10;
  p3xDiag_nt = 200;
  p3yDiag_nt = 430;
  
  logoNoText.beginShape();
  logoNoText.vertex(p1xDiagBottom_nt, p1yDiagBottom_nt);
  logoNoText.quadraticVertex(p3xDiag_nt, p3yDiag_nt, p2xDiagBottom_nt, p2yDiagBottom_nt);
  logoNoText.endShape();
  
  logoNoText.endDraw();
  
  // Weiße Pixel transparent machen
  logoNoText.loadPixels();
  for (int i = 0; i < logoNoText.pixels.length; i++) {
    color c = logoNoText.pixels[i];
    if (red(c) > 250 && green(c) > 250 && blue(c) > 250) {
      logoNoText.pixels[i] = color(255, 255, 255, 0);
    }
  }
  logoNoText.updatePixels();
  logoNoText.save("logo_" + colorName + "_notext_400x400.png");
  
  // Resize ohne Text
  for (int size : sizes) {
    PImage resized = logoNoText.get();
    resized.resize(size, size);
    resized.save("logo_" + colorName + "_notext_" + size + "x" + size + ".png");
  }
  
  println("✓ Logo " + colorName + " gespeichert (mit und ohne Text)");
}