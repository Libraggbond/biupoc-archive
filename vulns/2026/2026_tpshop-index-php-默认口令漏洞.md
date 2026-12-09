---
title: TPshop /index.php 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: TPshop
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GfWA6_MWQWu1BpXiYOmNz8Ar3wBL17xLPBzJo3Up2d0KtwZTpkShd9JMINEC7TAMh3BSGQfobi8N9nEk8C4Y
references:
- https://guokeya.github.io/post/YOOIZxLl9/
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-18759
- https://qkl.seebug.org/vuldb/ssvid-96921
- https://vulners.com/seebug/SSV:96926
- https://www.ddpoc.com/DVB-2023-4525.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/qingchenhh/qc_poc/blob/main/%E4%B8%80%E4%BA%9B%E4%B9%B1%E4%B8%83%E5%85%AB%E7%B3%9F%E7%9A%84POC.md
---

# TPshop /index.php 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GfWA6_MWQWu1BpXiYOmNz8Ar3wBL17xLPBzJo3Up2d0KtwZTpkShd9JMINEC7TAMh3BSGQfobi8N9nEk8C4Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：TPshop
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

TPshop是一款开源的电子商务系统，基于ThinkPHP框架开发，提供商品管理、订单管理、会员管理、营销推广等核心电商功能。该产品广泛应用于中小企业在线商城建设场景，帮助商家快速搭建功能完善的电子商务平台。TPshop后台登录接口存在默认口令漏洞，攻击者可使用默认凭据登录后台管理系统，获取系统控制权。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://guokeya.github.io/post/YOOIZxLl9/
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-18759
- https://qkl.seebug.org/vuldb/ssvid-96921
- https://vulners.com/seebug/SSV:96926
- https://www.ddpoc.com/DVB-2023-4525.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/qingchenhh/qc_poc/blob/main/%E4%B8%80%E4%BA%9B%E4%B9%B1%E4%B8%83%E5%85%AB%E7%B3%9F%E7%9A%84POC.md
