---
title: 万户ezEIP success.aspx 不安全的反序列化漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: 万户
product: 万usezeip
published: '2024-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bCPITWoMmLrj3GkE-JfeAmgpuDtLttnGWVEbSHvBI1mOImtFghGdyYt0FmwFrF42bgwdq8niu21aolazQ7Z6UeNoFmre-dFXqC_7MtKrCdvhqA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezEIP-success.aspx%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/wanhu/wanhu-ezEIP-success-rce.yaml
- https://cn-sec.com/archives/2812414.html
- https://cn-sec.com/archives/2776949.html
- https://www.ddpoc.com/poc/DVB-2023-5126.html
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
- https://blog.csdn.net/user_hs/article/details/143029798
- https://www.yingjikeji.cn/sys-nd/595.html
- https://xxb.fudan.edu.cn/43/51/c33375a410449/page.htm
- https://mrxn.net/jswz/ezEIP-whir_system-onlyvalid-fieldname-sqli.html
- https://avd.aliyun.com/detail?id=AVD-2023-1700035
---

# 万户ezEIP success.aspx 不安全的反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bCPITWoMmLrj3GkE-JfeAmgpuDtLttnGWVEbSHvBI1mOImtFghGdyYt0FmwFrF42bgwdq8niu21aolazQ7Z6UeNoFmre-dFXqC_7MtKrCdvhqA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：万usezeip
- **收录日期**：2024-06-06
- **PoC 状态**：Not yet public

## 描述

万户ezEIP存在不安全的反序列化漏洞。该漏洞是由于接口 success.aspx 对需要反序列化的数据没有经过充分验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezEIP-success.aspx%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/wanhu/wanhu-ezEIP-success-rce.yaml
- https://cn-sec.com/archives/2812414.html
- https://cn-sec.com/archives/2776949.html
- https://www.ddpoc.com/poc/DVB-2023-5126.html
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
- https://blog.csdn.net/user_hs/article/details/143029798
- https://www.yingjikeji.cn/sys-nd/595.html
- https://xxb.fudan.edu.cn/43/51/c33375a410449/page.htm
- https://mrxn.net/jswz/ezEIP-whir_system-onlyvalid-fieldname-sqli.html
- https://avd.aliyun.com/detail?id=AVD-2023-1700035
