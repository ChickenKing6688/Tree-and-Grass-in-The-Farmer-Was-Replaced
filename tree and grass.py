clear()
change_hat(Hats.Traffic_Cone)
do_a_flip()
while 1:
    # 两次循环
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            # 判断是否可收获
            if can_harvest():
                harvest()
            # 判断树的格子&检测水分浇水
            if j % 2 == 0 and i % 2 == 0:
                plant(Entities.Tree)
                if get_water() < 0.5:
                    use_item(Items.Water)
            elif j % 2 != 0 and i % 2 != 0:
                plant(Entities.Tree)
                if get_water() < 0.5:
                    use_item(Items.Water)
            # 移动方向
            move(North)
        move(East)
