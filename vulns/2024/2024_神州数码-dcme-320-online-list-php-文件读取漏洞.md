---
title: 神州数码 DCME-320 /online_list.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 神州数码
product: 神州数码DCME-320
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XbO6hoRYFQhtwSV6eGG2kEIAvpiO9hLBy9ZAaQr9sp2eX7-v9UnOF8XTzIheXT9DBIkHcbScF6HgLxScQYNS338tPNE6K1WgZFj8qZVWYth_MEbN
references:
- https://www.ddpoc.com/DVB-2024-8606.html
- https://cn-sec.com/archives/3555544.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/DCN/%E7%A5%9E%E5%B7%9E%E6%95%B0%E7%A0%81DCN%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3online_list.php%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3532933.html
- https://www.tutusec.com/811.html
- https://bdziyi.com/54926/
- https://cn-sec.com/archives/3513981.html
- https://axsec.blog.csdn.net/article/details/144524170
---

# 神州数码 DCME-320 /online_list.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XbO6hoRYFQhtwSV6eGG2kEIAvpiO9hLBy9ZAaQr9sp2eX7-v9UnOF8XTzIheXT9DBIkHcbScF6HgLxScQYNS338tPNE6K1WgZFj8qZVWYth_MEbN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：神州数码DCME-320
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

神州数码 DCME-320多核出口网关存在任意文件读取漏洞，攻击者无需身份验证即可通过访问online_list.php接口读取系统中的重要文件（如数据库配置文件、系统配置文件等）。此漏洞可能导致敏感信息泄露，进一步被利用进行更严重的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-8606.html
- https://cn-sec.com/archives/3555544.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/DCN/%E7%A5%9E%E5%B7%9E%E6%95%B0%E7%A0%81DCN%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3online_list.php%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3532933.html
- https://www.tutusec.com/811.html
- https://bdziyi.com/54926/
- https://cn-sec.com/archives/3513981.html
- https://axsec.blog.csdn.net/article/details/144524170
