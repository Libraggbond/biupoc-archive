---
title: EMLOG /index.php SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: EMLOG
published: '2025-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xAEi_XmqUysp0EqhYWicEc4jRTyHPcPXQV7u6SdTgXVi2S8cF0t2j0UlEcSatkh97vuYbg4Ey87qxw
references:
- https://github.com/emlog/emlog/security/advisories/GHSA-939m-47f7-m559
- https://www.cnblogs.com/xiaoyunxiaogang/p/18844823
- https://avd.aliyun.com/detail?id=AVD-2025-30372
- https://blog.csdn.net/gj204106/article/details/142314608
- https://www.ddpoc.com/DVB-2025-9043.html
- https://cn-sec.com/archives/3911948.html
- https://github.com/emlog/emlog/security/advisories/GHSA-w6xc-r6x5-m77c
- https://emlog.vip/thread-2131-1-1.html
- https://dar1in9s.github.io/2023/09/12/%E6%8C%96%E6%B4%9E/emlog/
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-39957
---

# EMLOG /index.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xAEi_XmqUysp0EqhYWicEc4jRTyHPcPXQV7u6SdTgXVi2S8cF0t2j0UlEcSatkh97vuYbg4Ey87qxw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：EMLOG
- **收录日期**：2025-05-09
- **PoC 状态**：Not yet public

## 描述

EMLOG 是一款轻量级开源博客和CMS建站系统，速度快、省资源、易上手，适合各种规模的站点搭建。EMLOG&nbsp;pro-2.5.7-2.5.8&nbsp; 路径/index.php 参数&nbsp;keyword 存在SQL注入漏洞，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/emlog/emlog/security/advisories/GHSA-939m-47f7-m559
- https://www.cnblogs.com/xiaoyunxiaogang/p/18844823
- https://avd.aliyun.com/detail?id=AVD-2025-30372
- https://blog.csdn.net/gj204106/article/details/142314608
- https://www.ddpoc.com/DVB-2025-9043.html
- https://cn-sec.com/archives/3911948.html
- https://github.com/emlog/emlog/security/advisories/GHSA-w6xc-r6x5-m77c
- https://emlog.vip/thread-2131-1-1.html
- https://dar1in9s.github.io/2023/09/12/%E6%8C%96%E6%B4%9E/emlog/
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-39957
