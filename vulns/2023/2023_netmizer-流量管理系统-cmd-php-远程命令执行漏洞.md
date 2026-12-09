---
title: Netmizer 流量管理系统 /cmd.php 远程命令执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Netmizer
published: '2023-07-26 13:44:35'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6OVpJcxtBocTBwFmIM9JNicfvurxIJrBo_pFQ5GB4IMctOLnxyFpBEACcKGV7jy4dUzeg3Xu7WMC56WlrAZWX3w_ppzxQoAFaCFkHS2TwIcTE-2t45g8zA
references:
- https://github.com/Threekiii/Awesome-POC/blob/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/NetMizer%20%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20cmd.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2301_81383433/article/details/146515867
- https://sxksec.cn/2025/05/08/lou-dong-zhi-shi-ku/netmizer-ri-zhi-guan-li-xi-tong-cmd-cun-zai-ming-ling-zhi-lou-dong/
- https://mrxn.net/jswz/data-manage-cmd-rce.html
- https://www.ddpoc.com/DVB-2022-3541.html
- https://cn-sec.com/archives/3882081.html
- https://github.com/yujiangxian/pocwiki/blob/main/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fcmd%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3725747.html
- https://github.com/Kento-Sec/poc/blob/master/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fcmd.php%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
---

# Netmizer 流量管理系统 /cmd.php 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6OVpJcxtBocTBwFmIM9JNicfvurxIJrBo_pFQ5GB4IMctOLnxyFpBEACcKGV7jy4dUzeg3Xu7WMC56WlrAZWX3w_ppzxQoAFaCFkHS2TwIcTE-2t45g8zA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Netmizer
- **收录日期**：2023-07-26 13:44:35
- **PoC 状态**：Not yet public

## 描述

Netmizer流量管理系统是一种网络流量管理解决方案，用于优化和控制企业网络中的流量。它旨在提供对网络流量的可视化、控制和优化，以提高网络性能、降低延迟和保证应用程序的质量。netmizer流量管理系统/data/manage/cmd.php文件存在远程命令执行漏洞，攻击者可未授权执行任意系统命令

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Awesome-POC/blob/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/NetMizer%20%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20cmd.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2301_81383433/article/details/146515867
- https://sxksec.cn/2025/05/08/lou-dong-zhi-shi-ku/netmizer-ri-zhi-guan-li-xi-tong-cmd-cun-zai-ming-ling-zhi-lou-dong/
- https://mrxn.net/jswz/data-manage-cmd-rce.html
- https://www.ddpoc.com/DVB-2022-3541.html
- https://cn-sec.com/archives/3882081.html
- https://github.com/yujiangxian/pocwiki/blob/main/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fcmd%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3725747.html
- https://github.com/Kento-Sec/poc/blob/master/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fcmd.php%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
