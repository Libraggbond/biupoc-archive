---
title: 三汇 SMG 网关管理软件 9-13pcap.php 存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: 三汇SMG网关管理软件
published: '2025-04-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HCAEfuewhWpDeuCC6DjZapkKnHvatVG0Eo2-zQiBG75izGUJ_hT-IUn0ljGxWjFQ74-QoJyWG02iyRjPK0acZyycQHxJibSOXZFSxNDf9elM99IjIXfPOZvR8wTYS28sXHBLJQ
references:
- https://www.ddpoc.com/DVB-2025-9033.html
- https://www.secevery.com/toBugInfo?id=1909184233920577538
- https://mrxn.net/jswz/synway-9-13pcap-rce.html
- https://mrxn.net/jswz/synway-down-fileread.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%89%E6%B1%87SMG-%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6-down.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3943128.html
- https://www.gm7.org/archives/32778
- https://ddpoc.com/DVB-2025-9034.html
---

# 三汇 SMG 网关管理软件 9-13pcap.php 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HCAEfuewhWpDeuCC6DjZapkKnHvatVG0Eo2-zQiBG75izGUJ_hT-IUn0ljGxWjFQ74-QoJyWG02iyRjPK0acZyycQHxJibSOXZFSxNDf9elM99IjIXfPOZvR8wTYS28sXHBLJQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：三汇SMG网关管理软件
- **收录日期**：2025-04-02
- **PoC 状态**：Not yet public

## 描述

SMG网关管理软件是杭州三汇信息工程有限公司的产品。该软件是与三汇SMG系列数字网关产品配套的管理工具，专为三汇SMG系列数字网关设计，提供了全面的配置、监控、管理和维护功能，帮助用户轻松实现网关设备的远程官和优化。三汇SMG网关管理软件9-13pcap.php接口存在任意文件读取漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9033.html
- https://www.secevery.com/toBugInfo?id=1909184233920577538
- https://mrxn.net/jswz/synway-9-13pcap-rce.html
- https://mrxn.net/jswz/synway-down-fileread.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E4%B8%89%E6%B1%87SMG-%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6-down.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3943128.html
- https://www.gm7.org/archives/32778
- https://ddpoc.com/DVB-2025-9034.html
