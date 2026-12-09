---
title: IPTV-管理系统-vpn.php id参数SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: IPTV
published: '2022-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W6o8OcNDM4QliA3AUi6znziWzVeesJ1P8znb3bmheygeoppCv5VeUGJYrZ4uD7izV20PWbiF-8zXuKtEw9ry3bSaFPCQbaZ897Iunw
references:
- https://www.ddpoc.com/DVB-2022-3496.html
---

# IPTV-管理系统-vpn.php id参数SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W6o8OcNDM4QliA3AUi6znziWzVeesJ1P8znb3bmheygeoppCv5VeUGJYrZ4uD7izV20PWbiF-8zXuKtEw9ry3bSaFPCQbaZ897Iunw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：IPTV
- **收录日期**：2022-03-21
- **PoC 状态**：Not yet public

## 描述

IPTV是一套优秀开源的系统程序，适配协议全面支持http https rtsp rtmp m3u8 flv mp4 msc p2p p3p p4p p5pp6p p7p p8p p9p tvbus vjms等等几乎所有格式，该系统vpn.php文件存在SQL注入。注入格式/vpn.php?id=322030and sleep(3)--+，需要先遍历出id数，可配合sleep()进行爆破。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3496.html
