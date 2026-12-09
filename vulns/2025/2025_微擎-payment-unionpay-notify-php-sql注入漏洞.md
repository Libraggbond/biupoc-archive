---
title: 微擎 /payment/unionpay/notify.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 微擎
published: '2025-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0KXyEXXvMADrsI2U5-QF5dojVM1NDCKyuNkmUmTNygV_c-93NjB3l1Wxbncm0Ea-C2iIKvLlBtrF1S6TO-xotbOW483nbrpOMIDa
references:
- https://qkl.seebug.org/vuldb/ssvid-92242
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E5%BE%AE%E6%93%8E/%E5%BE%AE%E6%93%8E%200.7%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/%E5%BE%AE%E6%93%8E/%E5%BE%AE%E6%93%8E%200.7%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/%E5%BE%AE%E6%93%8E%200.7%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md?hash=6b2qz0V8
---

# 微擎 /payment/unionpay/notify.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0KXyEXXvMADrsI2U5-QF5dojVM1NDCKyuNkmUmTNygV_c-93NjB3l1Wxbncm0Ea-C2iIKvLlBtrF1S6TO-xotbOW483nbrpOMIDa) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：微擎
- **收录日期**：2025-09-02
- **PoC 状态**：Not yet public

## 描述

微擎 /payment/unionpay/notify.php存在SQL注入漏洞，攻击者可以利用该漏洞获取服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-92242
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E5%BE%AE%E6%93%8E/%E5%BE%AE%E6%93%8E%200.7%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/%E5%BE%AE%E6%93%8E/%E5%BE%AE%E6%93%8E%200.7%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/%E5%BE%AE%E6%93%8E%200.7%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md?hash=6b2qz0V8
