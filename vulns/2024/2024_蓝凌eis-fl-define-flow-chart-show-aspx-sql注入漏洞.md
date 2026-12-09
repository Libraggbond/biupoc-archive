---
title: 蓝凌EIS fl_define_flow_chart_show.aspx SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: landray
product: 蓝凌EIS智慧协同平台
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8PTf2Y-bASMKXgx1AojrRr7dF5MLrQTj0EG4ThD3e2qN4srmzUPpNnAMK1c3h6pyTMkNAJx8ZLUTjTYOJU1609xEPIkS5rzUl3DzJe2rfwaU
references:
- https://github.com/ibaiw/2024Hvv/blob/main/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0fl_define_flow_chart_show.aspx%20SQL%E6%B3%A8%E5%85%A5.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E5%A4%9A%E4%B8%AA%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.md
- https://blog.csdn.net/qq_36618918/article/details/135485555
- https://mrxn.net/jswz/landray-eis-fl_define_edit-sqli.html
- https://www.cnblogs.com/0neOr2eR0/p/18723789
- https://cn-sec.com/archives/2544293.html
- https://xsx.tw/exploit/3430/
- https://avd.aliyun.com/detail?id=AVD-2023-1700337
- https://www.ddpoc.com/DVB-2023-5373.html
---

# 蓝凌EIS fl_define_flow_chart_show.aspx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8PTf2Y-bASMKXgx1AojrRr7dF5MLrQTj0EG4ThD3e2qN4srmzUPpNnAMK1c3h6pyTMkNAJx8ZLUTjTYOJU1609xEPIkS5rzUl3DzJe2rfwaU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：蓝凌EIS智慧协同平台
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

蓝凌EIS存在SQL注入漏洞。此漏洞是由于fl_define_flow_chart_show.aspx对于用户的输入缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ibaiw/2024Hvv/blob/main/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0fl_define_flow_chart_show.aspx%20SQL%E6%B3%A8%E5%85%A5.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E5%A4%9A%E4%B8%AA%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.md
- https://blog.csdn.net/qq_36618918/article/details/135485555
- https://mrxn.net/jswz/landray-eis-fl_define_edit-sqli.html
- https://www.cnblogs.com/0neOr2eR0/p/18723789
- https://cn-sec.com/archives/2544293.html
- https://xsx.tw/exploit/3430/
- https://avd.aliyun.com/detail?id=AVD-2023-1700337
- https://www.ddpoc.com/DVB-2023-5373.html
