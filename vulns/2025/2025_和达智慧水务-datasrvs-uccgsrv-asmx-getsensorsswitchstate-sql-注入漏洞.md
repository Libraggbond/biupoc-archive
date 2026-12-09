---
title: 和达智慧水务 /DataSrvs/UCCGSrv.asmx/GetSensorsSwitchState SQL 注入漏洞
cve: ''
severity: 严重
type: AI,HW-2025,SQL注入
vendor: ''
product: 和达智慧水务
published: '2025-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lzphwKwxYZiC0lahzItRCZu14OIZyBW026VyAfWK9XDnx5cM8qtF2KgwcLdqF9NZcb0cHUKqQQoA7SRC6lf8gnsTL6Vx97drPuAEcm3-ioc8bb6W6G5IQDPzo2yQQdtBn4KEm2irgsg9yzc
references:
- https://nosec.org/m/share/5890.html
- https://www.ddpoc.com/DVB-2023-5093.html
---

# 和达智慧水务 /DataSrvs/UCCGSrv.asmx/GetSensorsSwitchState SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lzphwKwxYZiC0lahzItRCZu14OIZyBW026VyAfWK9XDnx5cM8qtF2KgwcLdqF9NZcb0cHUKqQQoA7SRC6lf8gnsTL6Vx97drPuAEcm3-ioc8bb6W6G5IQDPzo2yQQdtBn4KEm2irgsg9yzc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,HW-2025,SQL注入
- **影响产品**：和达智慧水务
- **收录日期**：2025-07-07
- **PoC 状态**：Not yet public

## 描述

和达智慧水务系统的接口 /DataSrvs/UCCGSrv.asmx/GetSensorsSwitchState 存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，获取数据库中的敏感信息或对数据库进行未授权的操作，可能导致数据泄露、篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5890.html
- https://www.ddpoc.com/DVB-2023-5093.html
