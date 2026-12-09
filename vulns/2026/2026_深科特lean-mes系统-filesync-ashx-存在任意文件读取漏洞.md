---
title: 深科特LEAN MES系统 FileSync.ashx 存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: 深科特
product: 深科特LEAN MES系统
published: '2026-01-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ckw99mK75wCT_E67nSwn42LnygSNc78qSnuK1dLb5_9nsWy0ZV1AmkkzO8glD_uRP7iGPleaRhyf-pnpimzSpRMMLtP2uYe6_XTMlGpzFJHsotjFFMgydO89qTBKn78
references:
- https://mrxn.net/jswz/lean-mes-FileSync-fileupload-rce-ssrf-filerad.html
- http://cn-sec.com/archives/5130743.html
- https://cn-sec.com/archives/4927427.html
- https://www.gm7.org/archives/32328
- https://www.ddpoc.com/DVB-2026-10693.html
- https://security.zone.ci/secarticles/wx/514033.html
- https://www.gm7.org/archives/59836
---

# 深科特LEAN MES系统 FileSync.ashx 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ckw99mK75wCT_E67nSwn42LnygSNc78qSnuK1dLb5_9nsWy0ZV1AmkkzO8glD_uRP7iGPleaRhyf-pnpimzSpRMMLtP2uYe6_XTMlGpzFJHsotjFFMgydO89qTBKn78) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：深科特LEAN MES系统
- **收录日期**：2026-01-20
- **PoC 状态**：Not yet public

## 描述

深科特LEAN MES的 FileSync.ashx 接口存在文件读取漏洞，攻击者可以利用此漏洞获取系统内部敏感文件信息，造成信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/lean-mes-FileSync-fileupload-rce-ssrf-filerad.html
- http://cn-sec.com/archives/5130743.html
- https://cn-sec.com/archives/4927427.html
- https://www.gm7.org/archives/32328
- https://www.ddpoc.com/DVB-2026-10693.html
- https://security.zone.ci/secarticles/wx/514033.html
- https://www.gm7.org/archives/59836
