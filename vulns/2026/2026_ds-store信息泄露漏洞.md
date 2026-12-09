---
title: DS_Store信息泄露漏洞
cve: ''
severity: 低危
type: 信息泄漏
vendor: ''
product: DS_Store
published: '2026-06-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_OTf7gOwx_IlC-fTbpkqY_Dr6wPaPVFA4tfYxRBm5H2UZExDg0DjkeCKeTIX6XvODEHJX_Q
references:
- https://github.com/lijiejie/ds_store_exp
- https://github.com/Scorcsoft/forBy
- https://github.com/0xHJK/dumpall
- https://blog.csdn.net/qq_45521281/article/details/105774453
- https://www.cnblogs.com/websec80/p/17140890.html
- https://vulwiki.readthedocs.io/zh_CN/latest/web/ds_store/
- https://www.lijiejie.com/ds_store_exp_ds_store_file_disclosure_exploit/
- https://zhuanlan.zhihu.com/p/688657533
- https://en.wikipedia.org/wiki/.DS_Store
- https://maordayanofficial.medium.com/ds-store-hunting-uncovering-sensitive-data-in-bug-bounty-programs-fc3f925c9c52
---

# DS_Store信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_OTf7gOwx_IlC-fTbpkqY_Dr6wPaPVFA4tfYxRBm5H2UZExDg0DjkeCKeTIX6XvODEHJX_Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：DS_Store
- **收录日期**：2026-06-02
- **PoC 状态**：Not yet public

## 描述

DS_Store信息泄露漏洞，由于开发/设计人员在发布代码时未删除文件夹中隐藏的.DS_store，可能造成文件目录结构泄漏、源代码文件等敏感信息的泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/lijiejie/ds_store_exp
- https://github.com/Scorcsoft/forBy
- https://github.com/0xHJK/dumpall
- https://blog.csdn.net/qq_45521281/article/details/105774453
- https://www.cnblogs.com/websec80/p/17140890.html
- https://vulwiki.readthedocs.io/zh_CN/latest/web/ds_store/
- https://www.lijiejie.com/ds_store_exp_ds_store_file_disclosure_exploit/
- https://zhuanlan.zhihu.com/p/688657533
- https://en.wikipedia.org/wiki/.DS_Store
- https://maordayanofficial.medium.com/ds-store-hunting-uncovering-sensitive-data-in-bug-bounty-programs-fc3f925c9c52
