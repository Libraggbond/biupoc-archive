---
title: 29网课系统 /api/tourist.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: ''
product: 29网课系统
published: '2026-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9Ol4PVVxtin_Ux3FnK7vB4TksSAo5kCDHcm-7uvjcvjjEJefSr8-iE5olBHdi3hZg1_NmFCCA3EMr0NqeBkAy9bsouawwYqjUGhC
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0/29%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0epay.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145578393
- https://www.wsisp.com/helps/20831.html
- http://download.csdn.net/blog/column/8086319/140718261
---

# 29网课系统 /api/tourist.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9Ol4PVVxtin_Ux3FnK7vB4TksSAo5kCDHcm-7uvjcvjjEJefSr8-iE5olBHdi3hZg1_NmFCCA3EMr0NqeBkAy9bsouawwYqjUGhC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：29网课系统
- **收录日期**：2026-05-15
- **PoC 状态**：Not yet public

## 描述

29网课系统是一款在线教育平台系统，为教育机构和个人提供网课直播、录播、在线考试等教学管理功能。该系统广泛应用于在线教育、企业培训、知识付费等领域。29网课系统 /api/tourist.php 接口存在SQL注入漏洞，攻击者可利用该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0/29%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0epay.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145578393
- https://www.wsisp.com/helps/20831.html
- http://download.csdn.net/blog/column/8086319/140718261
