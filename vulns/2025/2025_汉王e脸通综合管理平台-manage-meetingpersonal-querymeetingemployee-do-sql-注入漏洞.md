---
title: 汉王e脸通综合管理平台 /manage/meetingPersonal/queryMeetingEmployee.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,HW-2025
vendor: 汉王
product: 汉王e脸通
published: '2025-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HJHYQ7MWajLI_RXKPM6vGBdwq-w49YqutkIyn8C9UqbKg4MSq73j2Iy5qnTitquvIJjq5BacFnLycUhWMGDPE_pWlHlBnD4GIXLJgIa7zohXT-SYmYRz9JYYZ3ottfoilWw7mDNEXsg2AccOSpT9ksztwzwwyQKp
references:
- https://mrxn.net/jswz/hanvon-efacego-queryMeetingEmployee-sqli.html
- https://www.ddpoc.com/DVB-2025-10007.html
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
- https://www.ddpoc.com/DVB-2025-9662.html
- https://nosec.org/m/share/5900.html
- https://cn-sec.com/archives/4363287.html
- https://blog.csdn.net/murphysec/article/details/149058449
---

# 汉王e脸通综合管理平台 /manage/meetingPersonal/queryMeetingEmployee.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HJHYQ7MWajLI_RXKPM6vGBdwq-w49YqutkIyn8C9UqbKg4MSq73j2Iy5qnTitquvIJjq5BacFnLycUhWMGDPE_pWlHlBnD4GIXLJgIa7zohXT-SYmYRz9JYYZ3ottfoilWw7mDNEXsg2AccOSpT9ksztwzwwyQKp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：汉王e脸通
- **收录日期**：2025-07-19
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是一款用于智慧园区管理的综合管理系统。该系统的 /manage/meetingPersonal/queryMeetingEmployee.do 接口存在SQL注入漏洞，攻击者可以通过构造恶意SQL查询来利用此漏洞。SQL注入漏洞可能导致敏感数据泄露、数据篡改或删除，甚至可能被用于执行恶意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-queryMeetingEmployee-sqli.html
- https://www.ddpoc.com/DVB-2025-10007.html
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
- https://www.ddpoc.com/DVB-2025-9662.html
- https://nosec.org/m/share/5900.html
- https://cn-sec.com/archives/4363287.html
- https://blog.csdn.net/murphysec/article/details/149058449
