---
title: KeySight N6854A和N6841A RF传感器不安全的反序列化漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: KeySight N6854A和N6841A RF传感器
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Y7GBqhYH6UkK9Y3dlqhu6e8uMdLvGeJNtfnzoROd38qrY-4lVOjSXg2Kn0i_M425R7M5tkSlLY68lbGH75dqQGmk_oifQ1_weMgDIhdbE4w46Mty35gLI0MgnUJK
references:
- https://www.cisa.gov/news-events/ics-advisories/icsa-22-146-01
- https://www.sonicwall.com/blog/keysight-rf-sensor-vulnerability
- https://www.keysight.com/au/en/strikes/exploits/webapp/exec/cve_2022_1660_keysight_n6854a_and_n6841a_rf_sensor_insecure_deserialization.xml
- https://advisories.checkpoint.com/defense/advisories/public/2022/cpai-2022-0716.html/
- https://www.cyber.gc.ca/en/alerts-advisories/control-systems-keysight-technologies-security-advisory-av22-291
- https://www.redpacketsecurity.com/keysight-n6854a-geolocation-server-and-n6841a-rf-sensor-software-code-execution-cve-2022-1660/
- https://www.keysight.com/tw/en/lib/software-detail/computer-software/n6854a-geolocation-server-and-n6841a-rf-sensor-software-sw319.html
- https://avd.aliyun.com/detail?id=AVD-2022-1660
- https://radicalnotion.ai/vendor/keysight
---

# KeySight N6854A和N6841A RF传感器不安全的反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y7GBqhYH6UkK9Y3dlqhu6e8uMdLvGeJNtfnzoROd38qrY-4lVOjSXg2Kn0i_M425R7M5tkSlLY68lbGH75dqQGmk_oifQ1_weMgDIhdbE4w46Mty35gLI0MgnUJK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：KeySight N6854A和N6841A RF传感器
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

KeySight N6854A和N6841A RF传感器中存在不安全的反序列化漏洞，此漏洞是由于处理请求时存在JAVA序列化问题导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisa.gov/news-events/ics-advisories/icsa-22-146-01
- https://www.sonicwall.com/blog/keysight-rf-sensor-vulnerability
- https://www.keysight.com/au/en/strikes/exploits/webapp/exec/cve_2022_1660_keysight_n6854a_and_n6841a_rf_sensor_insecure_deserialization.xml
- https://advisories.checkpoint.com/defense/advisories/public/2022/cpai-2022-0716.html/
- https://www.cyber.gc.ca/en/alerts-advisories/control-systems-keysight-technologies-security-advisory-av22-291
- https://www.redpacketsecurity.com/keysight-n6854a-geolocation-server-and-n6841a-rf-sensor-software-code-execution-cve-2022-1660/
- https://www.keysight.com/tw/en/lib/software-detail/computer-software/n6854a-geolocation-server-and-n6841a-rf-sensor-software-sw319.html
- https://avd.aliyun.com/detail?id=AVD-2022-1660
- https://radicalnotion.ai/vendor/keysight
