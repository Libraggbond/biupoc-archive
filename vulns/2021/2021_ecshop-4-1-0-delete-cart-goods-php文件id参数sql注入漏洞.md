---
title: ECShop 4.1.0 delete_cart_goods.php文件id参数SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: SHOP++
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bkhagVAh5LjkHoYKcYfaW3SPvZ02VG-iFkqF1LBod2HDPFI_uHyxvATvj3_IC7bt_Mf7hZXxRiTPII1pPu_X21e7-U1X_7lWX_qoWQZBwAZ8-E7TklZzA85p
references:
- https://www.ddpoc.com/DVB-2021-2234.html
---

# ECShop 4.1.0 delete_cart_goods.php文件id参数SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bkhagVAh5LjkHoYKcYfaW3SPvZ02VG-iFkqF1LBod2HDPFI_uHyxvATvj3_IC7bt_Mf7hZXxRiTPII1pPu_X21e7-U1X_7lWX_qoWQZBwAZ8-E7TklZzA85p) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SHOP++
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

ECShop是一款专业的电商商城系统,跨平台开源程序,源码支持免费下载!ECShop可以快速构建PC+微商城+APP+小程序等多终端商城,并支持二次开发定制化商城。其中ECShop 4.1.0delete_cart_goods.php文件id参数存在SQL注入漏洞，攻击者可通过构造sql语句获取数据库信息，甚至通过该漏洞获取服务器权限。如存在该漏洞，请前往https://www.ecshop.com/，登录注册下载，最新版本为4.1.1(已修复)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2234.html
