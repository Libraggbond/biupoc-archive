---
title: 泛微e-office index.php sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微eoffice
published: '2025-02-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4uyt5iCGpl0xrTkBlh-bB19yIDr8tpYXHICAQ7mBaLFhkyKXuQN56Zf_IchKsDEVNA8Avu-yLQheh_8
references:
- https://www.ddpoc.com/DVB-2025-8865.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-office%E7%B3%BB%E7%BB%9Fsms_page.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/eoffice-E-mobile-sms_page-detailid-sqli.html
- https://www.cnblogs.com/pursue-security/p/17677367.html
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Office%20group_xml.php%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/3888505.html
- http://www.aqtd.com/nd.jsp?fromColId=-1&id=6700&_ngc=-1
- https://github.com/emadshanab/goby-poc/blob/main/Weaver-E-Office-SQL-Injection-Vulnerability-(CNVD-2022-43246).json
---

# 泛微e-office index.php sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4uyt5iCGpl0xrTkBlh-bB19yIDr8tpYXHICAQ7mBaLFhkyKXuQN56Zf_IchKsDEVNA8Avu-yLQheh_8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微eoffice
- **收录日期**：2025-02-25
- **PoC 状态**：Not yet public

## 描述

泛微e-office是泛微公司面向中小型组织推出的OA产品,简单易用高效,部署快、投资少。提供免费试用体验。泛微e-office存在sql注入漏洞，攻击者可以构造恶意sql语句获取数据库权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8865.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-office%E7%B3%BB%E7%BB%9Fsms_page.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/eoffice-E-mobile-sms_page-detailid-sqli.html
- https://www.cnblogs.com/pursue-security/p/17677367.html
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Office%20group_xml.php%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/3888505.html
- http://www.aqtd.com/nd.jsp?fromColId=-1&id=6700&_ngc=-1
- https://github.com/emadshanab/goby-poc/blob/main/Weaver-E-Office-SQL-Injection-Vulnerability-(CNVD-2022-43246).json
