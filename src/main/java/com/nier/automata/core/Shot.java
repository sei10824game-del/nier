package com.nier.automata.core;

/** Projectile looks understood by client/ShotRenderer. */
public interface Shot {
    int ORB = 0, MISSILE = 1, SHELL = 2, MINE = 3, WELL = 4, EGO = 5, HOOP = 6, SCRAP = 7;
    int look();
    int color();
    /** Radius in blocks. */
    float radius();
}
