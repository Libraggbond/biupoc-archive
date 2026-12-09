---
title: vBulletin Moderator Control Panel 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: vbulletin
product: Panel
published: '2015-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r5ITqdWPKWX-iy_hk3aFj_8HhLKEyjzwTk3ajIsL_ZXGvUOHFyB1VmScERnSuN1oTke78W1slCHzIcgw6s9LeRHw39o6xW8tMzDvtOyv8Kg0Cdnjxg
references: []
---

# vBulletin Moderator Control Panel 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r5ITqdWPKWX-iy_hk3aFj_8HhLKEyjzwTk3ajIsL_ZXGvUOHFyB1VmScERnSuN1oTke78W1slCHzIcgw6s9LeRHw39o6xW8tMzDvtOyv8Kg0Cdnjxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：Panel
- **收录日期**：2015-01-03
- **PoC 状态**：Not yet public

## 描述

vBulletin是美国Internet Brands和vBulletin Solutions公司共同开发的一款开源的商业Web论坛程序。 vBulletin 4.2.2版本的Moderator Control Panel中存在跨站请求伪造漏洞，该漏洞源于modcp/banning.php脚本没有充分过滤‘username’参数。远程攻击者可利用该漏洞禁用用户或解除用户禁用，修改用户配置文件，编辑帖子或主题，发布贴子或主题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
