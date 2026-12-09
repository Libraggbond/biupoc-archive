---
title: 锐捷网络-EWEB系统 check.php 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 锐捷
product: 锐捷网络EWEB系统
published: '2025-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/trrDKcv4R2k3EdeUXp-C7a4tX2df52NrCkzeaxPGa6SiiNbbI3l_kApmGtZVkRlCTB01KiKUbmq9yy4vKl8Hpf9skSkB-kip8Bhnppj7ME83W7povw
references:
- https://mrxn.net/jswz/ruijieweb-check-fileread.html
- https://www.secevery.com/toBugInfo?id=1915321044627668994
- https://www.ddpoc.com/DVB-2023-5798.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96/page/2
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://peiqi.wgpsec.org/wiki/iot/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%20EG%E6%98%93%E7%BD%91%E5%85%B3%20download.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/3986364.html
- https://mrxn.net/jswz/ruijieweb-dhcp-fileread.html
- https://mrxn.net/jswz/ruijieweb-ipam-fileread.html
---

# 锐捷网络-EWEB系统 check.php 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/trrDKcv4R2k3EdeUXp-C7a4tX2df52NrCkzeaxPGa6SiiNbbI3l_kApmGtZVkRlCTB01KiKUbmq9yy4vKl8Hpf9skSkB-kip8Bhnppj7ME83W7povw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：锐捷网络EWEB系统
- **收录日期**：2025-04-24
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/ruijieweb-check-fileread.html
- https://www.secevery.com/toBugInfo?id=1915321044627668994
- https://www.ddpoc.com/DVB-2023-5798.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96/page/2
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://peiqi.wgpsec.org/wiki/iot/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%20EG%E6%98%93%E7%BD%91%E5%85%B3%20download.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/3986364.html
- https://mrxn.net/jswz/ruijieweb-dhcp-fileread.html
- https://mrxn.net/jswz/ruijieweb-ipam-fileread.html
