---
title: FineCMS v5.0.8 任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: finecms
product: FineCMS
published: '2022-06-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I8FncJ_f8vD7pMvfSrf1HYty1WSwjGIdpjO1FepUMDuKFG7Hs_N49vuWZtryBp4xLV5moMQjqTCnjmyo9668w08V
references:
- https://www.ddpoc.com/DVB-2022-3669.html
---

# FineCMS v5.0.8 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I8FncJ_f8vD7pMvfSrf1HYty1WSwjGIdpjO1FepUMDuKFG7Hs_N49vuWZtryBp4xLV5moMQjqTCnjmyo9668w08V) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：FineCMS
- **收录日期**：2022-06-07
- **PoC 状态**：Not yet public

## 描述

finecms5.0.8/finecms/dayrui/controllers/Api.php的data2函数存在任意文件上传，攻击者可以上传恶意文件控制服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3669.html
