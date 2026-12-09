---
title: 思迅商旗商业管理系统 QueryBackendLog SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 思迅商旗商业管理系统
published: '2024-12-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/n3uQOZOxdozX_n1aL99i-cOaifzZYc_i_g0dfn2pd_-VZmi-vLXR3RqDa9svH2M3nU_Sdo-ZKo7zrAtlryVMLYUxT1xH7GN7_-SJ3RaVKPlZj_eTWkyS_wo
references:
- https://www.secevery.com/toBugInfo?id=1863552419906764801
- https://avd.aliyun.com/detail?id=AVD-2024-1767334
- https://cn-sec.com/archives/tag/%E6%80%9D%E8%BF%85%E5%95%86%E6%97%97%E5%95%86%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F
- https://cn-sec.com/archives/4950932.html
- https://ddpoc.com/DVB-2025-8782.html
- http://wiki.tidesec.com/log
---

# 思迅商旗商业管理系统 QueryBackendLog SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n3uQOZOxdozX_n1aL99i-cOaifzZYc_i_g0dfn2pd_-VZmi-vLXR3RqDa9svH2M3nU_Sdo-ZKo7zrAtlryVMLYUxT1xH7GN7_-SJ3RaVKPlZj_eTWkyS_wo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：思迅商旗商业管理系统
- **收录日期**：2024-12-02
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1863552419906764801
- https://avd.aliyun.com/detail?id=AVD-2024-1767334
- https://cn-sec.com/archives/tag/%E6%80%9D%E8%BF%85%E5%95%86%E6%97%97%E5%95%86%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F
- https://cn-sec.com/archives/4950932.html
- https://ddpoc.com/DVB-2025-8782.html
- http://wiki.tidesec.com/log
