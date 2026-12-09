---
title: 深科特LEAN MES系统 MesATEApi.asmx 存在任意文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: 深科特
product: 深科特LEAN MES系统
published: '2026-01-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/edI-7WBCptMjErCOF_SEOO1Ec7I0jTyoNrHfm1wrxtAUMoops4oPv6uNe2Fn40SFtIvu_GHWsh44XML1dAJi9xfKVUcxc4jF5LzuVg1KwEF90v1yX0nylJ_462ufCqBA
references:
- https://cn-sec.com/archives/5045917.html
- https://www.ddpoc.com/DVB-2026-10608.html
- https://www.gm7.org/archives/45868
- https://zone.ci/secarticles/wx/502138.html
- http://wiki.tidesec.com/docs/Weapon/Weapon-1h614js85jpvo
- https://cn-sec.com/archives/5129352.html
- https://mrxn.net/jswz/lean-mes-ChooseImage-fileupload-rce-filedel.html
---

# 深科特LEAN MES系统 MesATEApi.asmx 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/edI-7WBCptMjErCOF_SEOO1Ec7I0jTyoNrHfm1wrxtAUMoops4oPv6uNe2Fn40SFtIvu_GHWsh44XML1dAJi9xfKVUcxc4jF5LzuVg1KwEF90v1yX0nylJ_462ufCqBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：深科特LEAN MES系统
- **收录日期**：2026-01-06
- **PoC 状态**：Not yet public

## 描述

该系统的 MesATEApi.asmx 接口存在文件上传漏洞，攻击者可以通过上传特制的aspx文件，执行恶意代码，从而获取服务器权限，导致系统安全受到严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/5045917.html
- https://www.ddpoc.com/DVB-2026-10608.html
- https://www.gm7.org/archives/45868
- https://zone.ci/secarticles/wx/502138.html
- http://wiki.tidesec.com/docs/Weapon/Weapon-1h614js85jpvo
- https://cn-sec.com/archives/5129352.html
- https://mrxn.net/jswz/lean-mes-ChooseImage-fileupload-rce-filedel.html
