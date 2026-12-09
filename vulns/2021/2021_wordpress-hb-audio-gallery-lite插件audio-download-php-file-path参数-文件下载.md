---
title: wordpress hb-audio-gallery-lite插件audio-download.php file_path参数-文件下载
cve: ''
severity: 高危
type: 任意文件下载
vendor: wordpress
product: WordPress
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ALEegaPLuwvz7oX7qx0BwUBuN-3M1w12u8AFQl8qyuGKsEkopSq8HBdkf0D9eJ5Woq1dwpKh9v_VEMc4UKH3ptlMmR65vn2QRFvm7ic1C01k9AC1rkq8BMdzY9l3m45f5Fc-K4v60j-K
references:
- https://www.ddpoc.com/DVB-2021-1694.html
---

# wordpress hb-audio-gallery-lite插件audio-download.php file_path参数-文件下载

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ALEegaPLuwvz7oX7qx0BwUBuN-3M1w12u8AFQl8qyuGKsEkopSq8HBdkf0D9eJ5Woq1dwpKh9v_VEMc4UKH3ptlMmR65vn2QRFvm7ic1C01k9AC1rkq8BMdzY9l3m45f5Fc-K4v60j-K) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件下载
- **影响产品**：WordPress
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】wordpress的hb-audio-gallery-lite插件 【漏洞描述】wordpress的hb-audio-gallery-lite插件/wp-content/plugins/hb-audio-gallery-lite/gallery/audio-download.php文件file_path参数目录遍历导致文件下载，可下载数据库配置文件，可以导致攻击者顺利进入数据库或者系统的敏感信息，甚至网站或者服务器沦陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1694.html
