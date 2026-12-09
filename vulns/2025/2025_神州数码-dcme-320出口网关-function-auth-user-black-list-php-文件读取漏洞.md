---
title: 神州数码 DCME-320出口网关 /function/auth/user/black_list.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 神州数码
product: 神州数码DCME-320
published: '2025-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5Zjk-ZIOhtBQ9jtCSoGcWnNzzCMdG3n06ShKZKIiYOaFYkPDS1W8uuYINJv3728L416avJJPaRssSTP7HG1pE2w4EV1L6-1rO8-pdVBYajtwrSMXgoAixHAis9IR34fMwL8ABUu8BkOrf8kz2QfG5_Th
references:
- https://avd.aliyun.com/detail?id=AVD-2024-42905
- https://nosec.org/m/share/5889.html
- https://www.ddpoc.com/DVB-2025-9996.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://buaq.net/go-322112.html
---

# 神州数码 DCME-320出口网关 /function/auth/user/black_list.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5Zjk-ZIOhtBQ9jtCSoGcWnNzzCMdG3n06ShKZKIiYOaFYkPDS1W8uuYINJv3728L416avJJPaRssSTP7HG1pE2w4EV1L6-1rO8-pdVBYajtwrSMXgoAixHAis9IR34fMwL8ABUu8BkOrf8kz2QfG5_Th) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：神州数码DCME-320
- **收录日期**：2025-07-04
- **PoC 状态**：Not yet public

## 描述

神州数码 DCME-320出口网关是一款企业级出口网关设备，提供高性能的网络管理和安全功能。其 /function/auth/user/black_list.php 接口存在任意文件读取漏洞，未经身份验证的攻击者可利用该漏洞读取系统重要文件（如数据库配置文件、系统配置文件等），可能导致敏感信息泄露和系统安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-42905
- https://nosec.org/m/share/5889.html
- https://www.ddpoc.com/DVB-2025-9996.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://buaq.net/go-322112.html
