---
title: A2425美团代付三合一微信小程序系统 /index.login/updateAvatar 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 美团代付三合一微信小程序系统
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oqcBck5-Ph6KDRDH_bIZw0Jpz6cZ_h3AvaONwwiMhdnqae2Z8gXGCY8m7Jp2dT5FNDW-1Yxu9aRC4ruJk_J554iXnhkRDxQ17HoCLWRKU_PZA-G17tMAzjkpBzIS_v1k4Pik0-8G66Gk1IGK8-HnxP5hhsDEr2w
references:
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://zhuanlan.zhihu.com/p/16431373845
- https://zhuanlan.zhihu.com/p/16825800553
---

# A2425美团代付三合一微信小程序系统 /index.login/updateAvatar 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oqcBck5-Ph6KDRDH_bIZw0Jpz6cZ_h3AvaONwwiMhdnqae2Z8gXGCY8m7Jp2dT5FNDW-1Yxu9aRC4ruJk_J554iXnhkRDxQ17HoCLWRKU_PZA-G17tMAzjkpBzIS_v1k4Pik0-8G66Gk1IGK8-HnxP5hhsDEr2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：美团代付三合一微信小程序系统
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

美团代付微信小程序系统是美团点评旗下的一款基于微信小程序技术开发的应用程序功能之一，它允许用户方便快捷地请求他人为自己支付订单费用。 随着移动支付的普及和微信小程序的广泛应用，美团作为中国领先的本地生活服务平台，推出了代付功能，以满足用户多样化的支付需求。其接口updateAvatar存在文件上传漏洞，攻击者可通过此漏洞上传文件，从而获取服务器敏感信息，控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://zhuanlan.zhihu.com/p/16431373845
- https://zhuanlan.zhihu.com/p/16825800553
