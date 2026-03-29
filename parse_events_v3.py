
import re
import json
import os

def parse_events_v3():
    all_text = ""
    for i in range(25, 99):
        path = f"/Users/zhangyunjie/Desktop/博1 26 Spring/EASTD143B/Project_YJ/ocr_output/page_{i}.txt"
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                all_text += f.read() + "\n"

    year_pattern = re.compile(r'^(\d{4}\s?年|[\u4e00-\u9fa5]+\d+\s?年|[\u4e00-\u9fa5]+\(公元前?\s?\d+\s?年\))', re.MULTILINE)
    date_pattern = re.compile(r'^(\d+\s?月\s?(\d+)?\s?[日]?|春|冬)', re.MULTILINE)

    events = []
    current_year = "未知"
    lines = all_text.split('\n')
    
    for line in lines:
        line = line.strip()
        if not line: continue
        if re.search(r'^\d+\s?\.$', line): continue

        y_match = year_pattern.match(line)
        if y_match:
            current_year = y_match.group(1).strip()
            continue
        
        d_match = date_pattern.match(line)
        if d_match:
            date_str = d_match.group(1).strip()
            content = line[d_match.end():].strip()
            # Inherit year
            full_time = f"{current_year} {date_str}"
            events.append({"time": full_time, "description": content, "year": current_year})
        else:
            if events: events[-1]["description"] += " " + line

    # Refined Keywords for Categorization
    cat_keywords = {
        "文化教育": ["学校", "小学", "中学", "师生", "学生", "校长", "报社", "艺术", "指导", "考察教育", "教育", "文艺", "体育", "排球", "足球", "表演", "科学", "颁奖", "奖", "幼儿园", "校庆", "教育局"],
        "经济产业": ["投资", "产值", "工业", "农业", "营业", "商场", "蚝", "盐", "外资", "出口", "港资", "公司", "实业", "发展区", "三来一补", "油", "款", "万雷", "效益"],
        "军事革命": ["游击队", "日军", "解放", "战斗", "护乡团", "大队", "武装", "烈士", "起义", "抗日", "进攻", "歼灭"],
        "社会民生": ["卫生", "救济", "医疗", "人口", "生活", "治安", "打击", "犯罪", "查获", "走私", "走访", "慰问", "计生", "案件"],
        "城乡建设": ["路", "工程", "自来水", "供电", "违章", "整治", "奠基", "旧城", "工业区", "破土动工", "剪彩", "通车", "规划"],
        "政治行政": ["正式成立", "任命", "撤销", "选举", "领导班子", "班子更换", "镇长", "书记", "主席", "挂牌", "改名为", "设立", "区划", "合并"]
    }

    final_events = []
    for e in events:
        desc = e["description"].strip()
        if len(desc) < 5: continue
        
        # Categorize with priority to specific domains
        category = "综合概况"
        # Check specific domains first, Politics VERY last with strict check
        for cat in ["文化教育", "经济产业", "军事革命", "社会民生", "城乡建设", "政治行政"]:
            if any(w in desc for w in cat_keywords[cat]):
                category = cat
                break
        
        # Cleanup Title (Keyword)
        # Remove OCR noise and meaningless single chars
        clean_desc = re.sub(r'^[一\?“”\s\-【】]*', '', desc)
        # Try to take the first logical segment or first 12 chars
        match = re.split(r'[，。！？]', clean_desc)
        title = match[0].strip() if match else clean_desc
        if len(title) > 15: title = title[:12] + "..."
        if len(title) < 2: continue # skip garbage

        final_events.append({
            "time": e["time"],
            "description": clean_desc,
            "category": category,
            "keyword": title,
            "year": e["year"]
        })

    # Add entity links
    entity_map = {}
    target_names = ["黄舒", "陈朝举", "陈文豹", "曾伯由", "彭沃", "曾建华", "余伟良", "何学文", "林若", "方苞", "潘强恩", "曾兴和", "张高丽", "李灏"]
    for i, e in enumerate(final_events):
        e["links"] = {}
        e["id"] = i
        for name in target_names:
            if name in e["description"]:
                if name not in entity_map: entity_map[name] = []
                entity_map[name].append(i)

    for name, ids in entity_map.items():
        if len(ids) > 1:
            for i, idx in enumerate(ids):
                prev_id = ids[i-1] if i > 0 else None
                next_id = ids[i+1] if i < len(ids) - 1 else None
                final_events[idx]["links"][name] = {"prev": prev_id, "next": next_id}

    with open("/Users/zhangyunjie/Desktop/博1 26 Spring/EASTD143B/Project_YJ/shajing_events.json", 'w', encoding='utf-8') as f:
        json.dump(final_events, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    parse_events_v3()
    print("Reparsed data with better categorization and titles.")
