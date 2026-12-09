---
title: SPON IP广播系统 login.php 硬编码账户漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: ''
product: SPON IP广播系统
published: '2023-10-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EqQffp9S2Cibv3WoF7Wm94d73QOTxbNUSKRngDy3AQ0Zh2p53YtjFPcWGBT_EWhRl1RXXZbaI0NQV6tNLKj4RvDmQR62Q6kT7RAJ1coG
references:
- https://blog.csdn.net/qq_36618918/article/details/135505868
- https://zhuanlan.zhihu.com/p/690554365
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Fmy_parser.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2022-3218.html
- https://blog.csdn.net/qq_36618918/article/details/135505063
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Nriver/wy876-POC
- https://update.nsfocus.com/update/listNewNfbDetail/v/ips7.0
- https://www.vulncheck.com/advisories/spon-ip-network-intercom-system-arbitrary-file-read
- https://rivers.chaitin.cn/blog/cqq6v8h0lnec5jjugl00
---

# SPON IP广播系统 login.php 硬编码账户漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EqQffp9S2Cibv3WoF7Wm94d73QOTxbNUSKRngDy3AQ0Zh2p53YtjFPcWGBT_EWhRl1RXXZbaI0NQV6tNLKj4RvDmQR62Q6kT7RAJ1coG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：SPON IP广播系统
- **收录日期**：2023-10-11
- **PoC 状态**：Not yet public

## 描述

世邦通信股份有限公司 SPON IP网络对讲广播系统 login.php 硬编码账户漏洞，攻击者可利用该账号密码登录后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_36618918/article/details/135505868
- https://zhuanlan.zhihu.com/p/690554365
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Fmy_parser.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2022-3218.html
- https://blog.csdn.net/qq_36618918/article/details/135505063
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Nriver/wy876-POC
- https://update.nsfocus.com/update/listNewNfbDetail/v/ips7.0
- https://www.vulncheck.com/advisories/spon-ip-network-intercom-system-arbitrary-file-read
- https://rivers.chaitin.cn/blog/cqq6v8h0lnec5jjugl00
