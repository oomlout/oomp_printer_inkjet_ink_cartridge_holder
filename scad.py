import copy
import opsc
import oobb
import oobb_base
import yaml
import os
import scad_help

def main(**kwargs):
    make_scad(**kwargs)

def make_scad(**kwargs):
    parts = []

    typ = kwargs.get("typ", "")

    if typ == "":
        #setup    
        #typ = "all"
        typ = "fast"
        #typ = "manual"

    oomp_mode = "project"
    #oomp_mode = "oobb"

    test = False
    #test = True

    if typ == "all":
        filter = ""; save_type = "all"; navigation = True; overwrite = True; modes = ["3dpr"]; oomp_run = True; test = False
        #default
        #filter = ""; save_type = "all"; navigation = True; overwrite = True; modes = ["3dpr"]; oomp_run = True; test = False
    elif typ == "fast":
        filter = ""; save_type = "none"; navigation = False; overwrite = True; modes = ["3dpr"]; oomp_run = False
        #default
        #filter = ""; save_type = "none"; navigation = False; overwrite = True; modes = ["3dpr"]; oomp_run = False
    elif typ == "manual":
    #filter
        filter = ""
        #filter = "test"

    #save_type
        save_type = "none"
        #save_type = "all"
        
    #navigation        
        #navigation = False
        navigation = True    

    #overwrite
        overwrite = True
                
    #modes
        #modes = ["3dpr", "laser", "true"]
        modes = ["3dpr"]
        #modes = ["laser"]    

    #oomp_run
        oomp_run = True
        #oomp_run = False    

    #adding to kwargs
    kwargs["filter"] = filter
    kwargs["save_type"] = save_type
    kwargs["navigation"] = navigation
    kwargs["overwrite"] = overwrite
    kwargs["modes"] = modes
    kwargs["oomp_mode"] = oomp_mode
    kwargs["oomp_run"] = oomp_run
    
       
    # project_variables
    if True:
        pass
    
    # declare parts
    if True:

        directory_name = os.path.dirname(__file__) 
        directory_name = directory_name.replace("/", "\\")
        project_name = directory_name.split("\\")[-1]
        #max 60 characters
        length_max = 40
        if len(project_name) > length_max:
            project_name = project_name[:length_max]
            #if ends with a _ remove it 
            if project_name[-1] == "_":
                project_name = project_name[:-1]
                
        #defaults
        kwargs["size"] = "oobb"
        kwargs["width"] = 1
        kwargs["height"] = 1
        kwargs["thickness"] = 3
        #oomp_bits
        if oomp_mode == "project":
            kwargs["oomp_classification"] = "project"
            kwargs["oomp_type"] = "github"
            kwargs["oomp_size"] = "oomlout"
            kwargs["oomp_color"] = project_name
            kwargs["oomp_description_main"] = ""
            kwargs["oomp_description_extra"] = ""
            kwargs["oomp_manufacturer"] = ""
            kwargs["oomp_part_number"] = ""
        elif oomp_mode == "oobb":
            kwargs["oomp_classification"] = "oobb"
            kwargs["oomp_type"] = "part"
            kwargs["oomp_size"] = ""
            kwargs["oomp_color"] = ""
            kwargs["oomp_description_main"] = ""
            kwargs["oomp_description_extra"] = ""
            kwargs["oomp_manufacturer"] = ""
            kwargs["oomp_part_number"] = ""

        part_default = {} 
       
        part_default["project_name"] = project_name
        part_default["full_shift"] = [0, 0, 0]
        part_default["full_rotations"] = [0, 0, 0]
        
        printers = []
        printers.append("printer_inkjet_a3_color_epson_photo_1400")
        printers.append("printer_inkjet_a3_color_epson_stylus_photo_r300")
        multiples  = []
        multiples.append(1)
        multiples.append(6)
        multiples.append(4)
        for printer in printers:
            for multiple in multiples:
                part = copy.deepcopy(part_default)
                p3 = copy.deepcopy(kwargs)
                
                if multiple == 6:
                    p3["width"] = 9                    
                elif multiple == 4:
                    p3["width"] = 7                    
                elif multiple == 1:
                    p3["width"] = 4
                if printer == "printer_inkjet_a3_color_epson_photo_1400":
                    p3["height"] = 5
                elif printer == "printer_inkjet_a3_color_epson_stylus_photo_r300":
                    p3["height"] = 6
                p3["thickness"] = 3
                p3["cartridge_multiple"] = multiple
                p3["printer"] = printer
                p3["extra"] = f"cartridge_holder_{multiple}_multiple"
                part["kwargs"] = p3
                nam = printer
                part["name"] = nam
                if oomp_mode == "oobb":
                    p3["oomp_size"] = nam
                if not test:
                    pass
                    parts.append(part)

            


    kwargs["parts"] = parts

    scad_help.make_parts(**kwargs)

    #generate navigation
    if navigation:
        sort = []
        #sort.append("extra")
        sort.append("name")
        sort.append("width")
        sort.append("height")
        sort.append("thickness")
        
        scad_help.generate_navigation(sort = sort)



def get_base(thing, **kwargs):

    prepare_print = kwargs.get("prepare_print", False)
    width = kwargs.get("width", 1)
    height = kwargs.get("height", 1)
    depth = kwargs.get("thickness", 3)                    
    rot = kwargs.get("rot", [0, 0, 0])
    pos = kwargs.get("pos", [0, 0, 0])
    extra = kwargs.get("extra", "")
    multiple = kwargs.get("cartridge_multiple", 1)
    #add plate
    if True:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "positive"
        p3["shape"] = f"oobb_plate"    
        p3["depth"] = depth
        #p3["holes"] = True         uncomment to include default holes
        #p3["m"] = "#"
        pos1 = copy.deepcopy(pos)         
        p3["pos"] = pos1
        oobb_base.append_full(thing,**p3)
        
        #add holes seperate
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "p"
        p3["shape"] = f"oobb_holes"
        p3["both_holes"] = True  
        p3["depth"] = depth
        p3["holes"] = ["top","bottom"]
        #p3["m"] = "#"
        pos1 = copy.deepcopy(pos)         
        p3["pos"] = pos1
        oobb_base.append_full(thing,**p3)

    #add extra plate
    if True:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "positive"
        p3["shape"] = f"oobb_plate"    
        p3["width"] = width-2
        p3["depth"] = 30

        #p3["holes"] = True         uncomment to include default holes
        #p3["m"] = "#"
        pos1 = copy.deepcopy(pos)         
        p3["pos"] = pos1
        oobb_base.append_full(thing,**p3)
        
    #add cartridge_slots
    lift_cartridge = 1
    if True:
        multiple = multiple
        spacing = 15
        for i in range(multiple):
            shift_x = (i - (multiple-1)/2) * spacing
            pos2 = copy.deepcopy(pos)
            pos2[0] += shift_x
            pos2[2] += lift_cartridge

            parts = []
            parts = get_cartridge(kwargs = kwargs, pos2 = pos2)

            for part in parts:
                oobb_base.append_full(thing, **part)

    if prepare_print:
        #put into a rotation object
        components_second = copy.deepcopy(thing["components"])
        return_value_2 = {}
        return_value_2["type"]  = "rotation"
        return_value_2["typetype"]  = "p"
        pos1 = copy.deepcopy(pos)
        pos1[0] += 50
        return_value_2["pos"] = pos1
        return_value_2["rot"] = [180,0,0]
        return_value_2["objects"] = components_second
        
        thing["components"].append(return_value_2)

    
        #add slice # top
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "n"
        p3["shape"] = f"oobb_slice"
        pos1 = copy.deepcopy(pos)
        pos1[0] += -500/2
        pos1[1] += 0
        pos1[2] += -500/2        
        p3["pos"] = pos1
        #p3["m"] = "#"
        oobb_base.append_full(thing,**p3)

def get_cartridge(kwargs = {}, pos2 = [0,0,0]):
    parts = []
    
    clear = 1
    depth_cylinder = 6.5
    p3 = copy.deepcopy(kwargs)
    p3["type"] = "negative"
    p3["shape"] = f"oobb_cube"
    
    printer = kwargs.get("printer", "")

    if printer == "printer_inkjet_a3_color_epson_photo_1400":
        wid = 12 + clear
        hei = 66 + clear
        dep = 47  + clear
    elif printer == "printer_inkjet_a3_color_epson_stylus_photo_r300":
        wid = 12.5 + clear
        hei = 75 + clear
        dep = 49  + clear
    size = [wid, hei, dep]
    p3["size"] = size
    #p3["m"] = "#"
    pos1 = copy.deepcopy(pos2)         
    pos1[2] += depth_cylinder
    p3["pos"] = pos1
    parts.append(p3)

    #add cylinder clearout oobb_cube
    if True:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "negative"
        p3["shape"] = f"oobb_cube"
        
        if printer == "printer_inkjet_a3_color_epson_photo_1400":
            wid = 12 + clear
            hei = 23 + clear
            dep = depth_cylinder  + clear
        elif printer == "printer_inkjet_a3_color_epson_stylus_photo_r300":
            wid = 12.5 + clear
            hei = 37 + clear
            dep = depth_cylinder  + clear
        size = [wid, hei, dep]
        p3["size"] = size
        p3["m"] = "#"
        pos1 = copy.deepcopy(pos2)
        pos1[1] += 18.5
        pos1[2] += 0
        p3["pos"] = pos1
        parts.append(p3)

    #add cylinder
    if False:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "negative"
        p3["shape"] = f"oobb_cylinder"
        p3["radius"] = (6 + clear*2)/2
        dep = depth_cylinder
        p3["depth"] = dep
        p3["m"] = "#"
        pos1 = copy.deepcopy(pos2)
        pos1[1] += 18.5
        pos1[2] += dep/2
        p3["pos"] = pos1
        parts.append(p3)

    return parts

if __name__ == '__main__':
    kwargs = {}
    main(**kwargs)