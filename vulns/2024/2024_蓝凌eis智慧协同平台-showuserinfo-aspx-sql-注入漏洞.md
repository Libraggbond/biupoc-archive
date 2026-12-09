---
title: 蓝凌EIS智慧协同平台 /ShowUserInfo.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,HW-2024
vendor: landray
product: 蓝凌EIS智慧协同平台
published: '2024-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/x-gIVZhG_4HcczAC0rp06EWnGFrWLFUIfRuUfijAjan2WpdpHPjlW-Ht_NYNKn8mfJPuccUzJKQc4BR0CZeX7LkIlKIJEyEA4sx3AE9t2xp4CrUcIMqRvQIk
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E5%A4%9A%E4%B8%AA%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.md
- https://avd.aliyun.com/detail?id=AVD-2023-1700337
- https://www.cnvd.org.cn/flaw/flawListByManu/69384
- https://blog.csdn.net/qq_36618918/article/details/135485555
- https://cn-sec.com/archives/2544293.html
- https://www.ddpoc.com/DVB-2023-5373.html
- https://www.cnblogs.com/0neOr2eR0/p/18723789
- https://mrxn.net/jswz/landray-eis-fl_define_edit-sqli.html
- https://www.ctfiot.com/140313.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0rpt_listreport_definefield.aspx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 蓝凌EIS智慧协同平台 /ShowUserInfo.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x-gIVZhG_4HcczAC0rp06EWnGFrWLFUIfRuUfijAjan2WpdpHPjlW-Ht_NYNKn8mfJPuccUzJKQc4BR0CZeX7LkIlKIJEyEA4sx3AE9t2xp4CrUcIMqRvQIk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2024
- **影响产品**：蓝凌EIS智慧协同平台
- **收录日期**：2024-08-06
- **PoC 状态**：Not yet public

## 描述

蓝凌软件成立于2001年，是数智化办公专家、国家高新技术企业、知识管理国家标准制定者、信创供应商10强；居于中国数字化办公与知识管理市场领先地位；公司秉承“赋能数字化转型，让组织更智慧”的使命，通过新一代组织协同与应用开发平台，助力各类组织实现高效办公与数字化转型。蓝凌软件的OA、门户、BPM流程、低代码等产品，大量应用于国企、制造、金融、能源、医疗、教育等行业百强及中国500强企业，在150+细分行业积累了50000家中大型客户

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E5%A4%9A%E4%B8%AA%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.md
- https://avd.aliyun.com/detail?id=AVD-2023-1700337
- https://www.cnvd.org.cn/flaw/flawListByManu/69384
- https://blog.csdn.net/qq_36618918/article/details/135485555
- https://cn-sec.com/archives/2544293.html
- https://www.ddpoc.com/DVB-2023-5373.html
- https://www.cnblogs.com/0neOr2eR0/p/18723789
- https://mrxn.net/jswz/landray-eis-fl_define_edit-sqli.html
- https://www.ctfiot.com/140313.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0rpt_listreport_definefield.aspx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
