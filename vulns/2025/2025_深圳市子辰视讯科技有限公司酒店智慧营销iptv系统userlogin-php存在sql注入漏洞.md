---
title: 深圳市子辰视讯科技有限公司酒店智慧营销IPTV系统userlogin.php存在sql注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: IPTV系统
published: '2025-02-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7lG6Ie-YklZXsQY-fmxyLlw3J6RQeTTx7FgP2TgfdR5V2pt8F2gYfF_rh7t_tw-H3X9qT3SKVUS8yzH8K_Vg5j1o7ivmgZYQ0YOH__lf79pV2FgIBXr3_Kl0isYGT38Knw8svRzAGmbFvwZyslAf6l0eduaXQzKH2bnm_huXoyM
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/IPTV%E7%B3%BB%E7%BB%9F/%E9%85%92%E5%BA%97%E6%99%BA%E6%85%A7%E8%90%A5%E9%94%80IPTV%E7%B3%BB%E7%BB%9Fuserlogin.php%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8795.html
- https://blog.csdn.net/jd_cx/article/details/148234025
- https://github.com/Ice-001/POC-eeeeeeeeee-code
---

# 深圳市子辰视讯科技有限公司酒店智慧营销IPTV系统userlogin.php存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7lG6Ie-YklZXsQY-fmxyLlw3J6RQeTTx7FgP2TgfdR5V2pt8F2gYfF_rh7t_tw-H3X9qT3SKVUS8yzH8K_Vg5j1o7ivmgZYQ0YOH__lf79pV2FgIBXr3_Kl0isYGT38Knw8svRzAGmbFvwZyslAf6l0eduaXQzKH2bnm_huXoyM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：IPTV系统
- **收录日期**：2025-02-18
- **PoC 状态**：Not yet public

## 描述

子辰视讯IPTV系统拥有电信级全业务功能，支持电视直播（IGMP组播模式和HLS单播模式同时）、4K超高清、时移回看、内网视频点播、外网OTT点播、桌面定制、应用推送、字幕广告、挂角广告、用户认证计费和到期提醒等。该系统userlogin.php存在sql注入漏洞,攻击者可利用该漏洞获取系统信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/IPTV%E7%B3%BB%E7%BB%9F/%E9%85%92%E5%BA%97%E6%99%BA%E6%85%A7%E8%90%A5%E9%94%80IPTV%E7%B3%BB%E7%BB%9Fuserlogin.php%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8795.html
- https://blog.csdn.net/jd_cx/article/details/148234025
- https://github.com/Ice-001/POC-eeeeeeeeee-code
