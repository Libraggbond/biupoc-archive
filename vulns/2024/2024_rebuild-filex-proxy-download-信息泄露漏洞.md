---
title: Rebuild /filex/proxy-download 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: ''
product: HTTP
published: '2024-02-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C1UOwpQs3ReSDyBv2V_hIsWEpsPhPGLBr3dMTkV0TbRpasOWMkjfAllNQEPFJUD7MuxOiniudsxnFfiWCe4c2CFA6exOuRrZo9NZ
references:
- https://stack.chaitin.com/vuldb/detail/e466667b-5517-4446-9fa1-2b5f34edd503
---

# Rebuild /filex/proxy-download 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C1UOwpQs3ReSDyBv2V_hIsWEpsPhPGLBr3dMTkV0TbRpasOWMkjfAllNQEPFJUD7MuxOiniudsxnFfiWCe4c2CFA6exOuRrZo9NZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：HTTP
- **收录日期**：2024-02-01
- **PoC 状态**：Not yet public

## 描述

Rebuild是一个高度可定制化的企业管理系统。 Rebuild 3.5.5 及之前版本存在信息泄露漏洞，该漏洞源于/filex/proxy-download的QiniuCloud.getStorageFile函数存在安全问题，通过参数 url 导致信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/e466667b-5517-4446-9fa1-2b5f34edd503
