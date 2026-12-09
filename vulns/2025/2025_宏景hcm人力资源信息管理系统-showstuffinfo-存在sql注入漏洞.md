---
title: 宏景HCM人力资源信息管理系统 ShowStuffInfo 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景HCM人力资源信息管理系统
published: '2025-12-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I8Bn8y2svIfWVDUnJc016aceRUjNqgJgkbgdp0Y8UBfb-uzYWIU3dvJQN7c2bOBycM9p2RGu6Xhgh0gDWZ03xZPvcQpgXMmpnfKj6170rnP0L_eo9Byr6EfF-j-e8NpF8DVhkaAO
references:
- https://ddpoc.com/DVB-2025-10414.html
- https://www.ddpoc.com/DVB-2024-7178.html
- https://ddpoc.com/DVB-2024-7812.html
- https://www.ddpoc.com/DVB-2024-7388.html
- https://www.ddpoc.com/DVB-2025-9335.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6showmediainfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_40550150/article/details/137384668
---

# 宏景HCM人力资源信息管理系统 ShowStuffInfo 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I8Bn8y2svIfWVDUnJc016aceRUjNqgJgkbgdp0Y8UBfb-uzYWIU3dvJQN7c2bOBycM9p2RGu6Xhgh0gDWZ03xZPvcQpgXMmpnfKj6170rnP0L_eo9Byr6EfF-j-e8NpF8DVhkaAO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景HCM人力资源信息管理系统
- **收录日期**：2025-12-04
- **PoC 状态**：Not yet public

## 描述

宏景HCM人力资源信息管理系统 ShowStuffInfo 接口存在sql注入漏洞，攻击者可以通过该情况获取大量数据库信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10414.html
- https://www.ddpoc.com/DVB-2024-7178.html
- https://ddpoc.com/DVB-2024-7812.html
- https://www.ddpoc.com/DVB-2024-7388.html
- https://www.ddpoc.com/DVB-2025-9335.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6showmediainfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_40550150/article/details/137384668
