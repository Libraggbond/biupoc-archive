---
title: 用友ISM系统 XXE 任意文件读取漏洞
cve: ''
severity: 高危
type: XXE
vendor: 用友
product: 用友ISM系统
published: '2025-07-14 17:08:37'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/530B7K4EJrs1RwScvbRPoxnk2Rgt5MXN7fRfyeU5TMCa5V8db7zEcD47aQOa-bvHNMrmbfC2OhKuunrDzV0OoOJ9fppWZGg
references:
- https://cn-sec.com/archives/2366706.html
- https://www.cnblogs.com/pa0fu/p/18269330
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-IServiceEntryPoint-getResult-xxe.html
- https://zone.huoxian.cn/d/201-ncxxe
- https://cn-sec.com/archives/2280072.html
- https://www.cnblogs.com/pa0fu/p/18269348
---

# 用友ISM系统 XXE 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/530B7K4EJrs1RwScvbRPoxnk2Rgt5MXN7fRfyeU5TMCa5V8db7zEcD47aQOa-bvHNMrmbfC2OhKuunrDzV0OoOJ9fppWZGg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：用友ISM系统
- **收录日期**：2025-07-14 17:08:37
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2366706.html
- https://www.cnblogs.com/pa0fu/p/18269330
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-IServiceEntryPoint-getResult-xxe.html
- https://zone.huoxian.cn/d/201-ncxxe
- https://cn-sec.com/archives/2280072.html
- https://www.cnblogs.com/pa0fu/p/18269348
