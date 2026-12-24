package com.nier.automata.unit.ally;

import com.nier.automata.client.NierModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.CubeListBuilder;
import net.minecraft.client.model.geom.builders.MeshDefinition;
import net.minecraft.client.model.geom.builders.PartDefinition;
import net.minecraft.util.Mth;

/**
 * Client-only humanoid base for the android roster. Skeleton (tools/mesh/human.py, all names unique): body(hips) > torso > chest > head,
 * rightArm > rightForearm > weapon, leftArm > leftForearm; body > rightLeg/leftLeg > Shin > Foot, pod. Units add weapon sub-bones and hair/coat chains.
 */
public class AllyModel<T extends AllyUnit> extends NierModel<T> {
    protected AllyModel(ModelPart root) { super(root); }

    protected ModelPart b(String n) { return bones.get(n); }

    @Override protected void idle(T e, float ls, float la, float age, float yaw, float pitch) {
        float sw = Mth.cos(ls * 0.6662f) * 1.2f * la;
        ModelPart h = b("head");
        if (h != null) { h.yRot += yaw * Mth.DEG_TO_RAD; h.xRot += pitch * Mth.DEG_TO_RAD; }
        float breathe = Mth.sin(age * 0.08f);
        if (b("torso") != null) b("torso").xRot += 0.03f * breathe + la * 0.15f;
        if (b("rightArm") != null) { b("rightArm").xRot -= sw * 0.7f; b("rightArm").zRot += 0.06f + 0.03f * breathe; }
        if (b("leftArm") != null) { b("leftArm").xRot += sw * 0.7f; b("leftArm").zRot -= 0.06f + 0.03f * breathe; }
        if (b("rightLeg") != null) b("rightLeg").xRot += sw;
        if (b("leftLeg") != null) b("leftLeg").xRot -= sw;
        if (b("pod") != null) { b("pod").y += Mth.sin(age * 0.1f) * 1.2f; b("pod").yRot += Mth.sin(age * 0.03f) * 0.3f; }
    }
}
