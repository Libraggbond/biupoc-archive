---
title: 致远互联FE协作办公平台 /ncsubjass.j%73p SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 致远
product: FE协作办公平台
published: '2024-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vsV5oJDd1YCPh_B881zbI3vYQVWX-LSirzFe6w4FBTdoqgL2Rf4qvxFeANi6mQsr9NmdIkWfgALPFE_rIJfRXIErsKz-n_qDusLG9Ik26tt4xXLTwMj67clATIFq
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0ncsubjass%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://rivers.chaitin.cn/blog/cqorbt90lnec5jjuga3g
- https://cn-sec.com/archives/2862159.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/seeyon/seeyon-fe-ncsubjass-sqli.yaml
- https://cn-sec.com/archives/2869285.html
- https://cn-sec.com/archives/2869558.html
---

# 致远互联FE协作办公平台 /ncsubjass.j%73p SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vsV5oJDd1YCPh_B881zbI3vYQVWX-LSirzFe6w4FBTdoqgL2Rf4qvxFeANi6mQsr9NmdIkWfgALPFE_rIJfRXIErsKz-n_qDusLG9Ik26tt4xXLTwMj67clATIFq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：FE协作办公平台
- **收录日期**：2024-11-01
- **PoC 状态**：Not yet public

## 描述

致远互联FE协作办公平台是一款为企业提供全方位协同办公解决方案的产品。它集成了多个功能模块，旨在帮助企业实现高效的团队协作、信息共享和文档管理。致远互联FE协作办公平台 /ncsubjass.j%73p接口处存在SQL注入漏洞,未经身份验证的攻击者可以通过此漏洞获取数据库敏感信息，深入利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94FE%E5%8D%8F%E4%BD%9C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0ncsubjass%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://rivers.chaitin.cn/blog/cqorbt90lnec5jjuga3g
- https://cn-sec.com/archives/2862159.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/seeyon/seeyon-fe-ncsubjass-sqli.yaml
- https://cn-sec.com/archives/2869285.html
- https://cn-sec.com/archives/2869558.html
