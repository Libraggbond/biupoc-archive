---
title: emlog index.php sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Emlog
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KceQAK8wY-Ros4j5nil6DCwo1nuonnm7SNNpyKm8aEV9TKmooorwgfog-52_cPFLKTB9ssqqY-s
references:
- https://github.com/emlog/emlog/security/advisories/GHSA-w6xc-r6x5-m77c
- https://cn-sec.com/archives/3911948.html
- https://www.cnblogs.com/xiaoyunxiaogang/p/18844823
- https://www.ddpoc.com/DVB-2025-9043.html
- https://emlog.vip/thread-2131-1-1.html
- https://github.com/emlog/emlog/security/advisories/GHSA-939m-47f7-m559
- https://avd.aliyun.com/detail?id=AVD-2025-30372
- https://dar1in9s.github.io/2023/09/12/%E6%8C%96%E6%B4%9E/emlog/
- https://cn-sec.com/archives/3927511.html
---

# emlog index.php sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KceQAK8wY-Ros4j5nil6DCwo1nuonnm7SNNpyKm8aEV9TKmooorwgfog-52_cPFLKTB9ssqqY-s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Emlog
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

emlog是一款基于PHP和MySQL的博客和CMS建站系统，支持Markdown编辑器、插件扩展、自定义外观、多媒体资源和SEO优化等功能。在index.php接口参数中数据没有参数化导致sql注入产生

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/emlog/emlog/security/advisories/GHSA-w6xc-r6x5-m77c
- https://cn-sec.com/archives/3911948.html
- https://www.cnblogs.com/xiaoyunxiaogang/p/18844823
- https://www.ddpoc.com/DVB-2025-9043.html
- https://emlog.vip/thread-2131-1-1.html
- https://github.com/emlog/emlog/security/advisories/GHSA-939m-47f7-m559
- https://avd.aliyun.com/detail?id=AVD-2025-30372
- https://dar1in9s.github.io/2023/09/12/%E6%8C%96%E6%B4%9E/emlog/
- https://cn-sec.com/archives/3927511.html
