---
title: 用友NC-Cloud process存在SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5_yQouHV8QWZNf1v7XwA32lcWmhyiwWGQZeMEoxOwjLUt_NBMxyjtbqs9xWW23OnnrEp7E78zUfKKgBTjXmyXV-Njm1G-w
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-process%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/mashiro_hibiki/article/details/144143635
- https://www.ddpoc.com/DVB-2024-8492.html
- https://cn-sec.com/archives/3419532.html
- https://cn-sec.com/archives/3477621.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9FqueryStaffByName%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443510
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49425
---

# 用友NC-Cloud process存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5_yQouHV8QWZNf1v7XwA32lcWmhyiwWGQZeMEoxOwjLUt_NBMxyjtbqs9xWW23OnnrEp7E78zUfKKgBTjXmyXV-Njm1G-w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

用友NC-Cloud，大型企业数字化平台， 聚焦数字化管理、数字化经营、数字化商业，帮助大型企业实现人、财、物、客的全面数字化，从而驱动业务创新与管理变革，与企业管理者一起重新定义未来的高度。用友NC-Cloud的process接口被发现存在SQL注入漏洞，攻击者可通过构造恶意参数对数据库执行未授权操作，导致敏感数据泄露或系统被篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-process%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/mashiro_hibiki/article/details/144143635
- https://www.ddpoc.com/DVB-2024-8492.html
- https://cn-sec.com/archives/3419532.html
- https://cn-sec.com/archives/3477621.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9FqueryStaffByName%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443510
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49425
