---
title: DSMall /index.php 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: DSMall
published: '2026-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/biE3-EcWePvpZiJi1gJtunCk4ALeV8PGFTPY-qtvCuKJzVWc7VTy87zANbts8evgoxrp6D8q61Jp_kA7Yg
references:
- https://avd.aliyun.com/detail?id=AVD-2021-888896
- https://rivers.chaitin.cn/blog/cq94qv10lnechd2442p0
- https://ddpoc.com/DVB-2025-8729.html
- https://avd.aliyun.com/detail?id=AVD-2021-902976
- https://github.com/csdeshang/DSMall-open
---

# DSMall /index.php 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/biE3-EcWePvpZiJi1gJtunCk4ALeV8PGFTPY-qtvCuKJzVWc7VTy87zANbts8evgoxrp6D8q61Jp_kA7Yg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：DSMall
- **收录日期**：2026-04-30
- **PoC 状态**：Not yet public

## 描述

DSMall是一款开源的多商户B2B2C商城系统，基于ThinkPHP框架开发，提供完整的电子商务解决方案。该系统支持多商户入驻、分销管理、优惠券、拼团、秒杀等功能，广泛应用于电商、零售、O2O等行业场景。DSMall的 /index.php?s=home/article/index 接口存在代码执行漏洞，攻击者可通过img参数构造恶意PHP代码，由于系统对命令执行函数过滤不严格，攻击者可绕过黑名单限制执行任意PHP代码，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2021-888896
- https://rivers.chaitin.cn/blog/cq94qv10lnechd2442p0
- https://ddpoc.com/DVB-2025-8729.html
- https://avd.aliyun.com/detail?id=AVD-2021-902976
- https://github.com/csdeshang/DSMall-open
