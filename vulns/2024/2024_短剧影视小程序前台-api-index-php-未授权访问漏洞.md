---
title: 短剧影视小程序前台 /api/Index.php 未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: 短剧影视小程序前台
published: '2024-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kjtgJQViMZdnnvCR9FImjAhV6KzXQ51yfOpqXIUgEwBqawVsYZkM1XFvYegQQ3v3jYEq3pggjmsEoSMi5-yOwXbBNu5l5UedSC3AqrlI1bGLs-iuUBEXRl45KA
references: []
---

# 短剧影视小程序前台 /api/Index.php 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kjtgJQViMZdnnvCR9FImjAhV6KzXQ51yfOpqXIUgEwBqawVsYZkM1XFvYegQQ3v3jYEq3pggjmsEoSMi5-yOwXbBNu5l5UedSC3AqrlI1bGLs-iuUBEXRl45KA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：短剧影视小程序前台
- **收录日期**：2024-10-25
- **PoC 状态**：Not yet public

## 描述

2024年最新新版小剧场短剧影视小程序源码+风口项目 ，短剧APP 小程序源码 风口项目 ，短剧app 小程序 &nbsp;H5 &nbsp;多端程序 对接了易支付，在 /api/controller/Index.php 控制器的index方法中，很明显地存在 where 查询网站信息及User表中的字段，并且将所有用户枚举出来，且因为 $noNeedLogin = ['*'] 导致所有接口都无权限验证.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
