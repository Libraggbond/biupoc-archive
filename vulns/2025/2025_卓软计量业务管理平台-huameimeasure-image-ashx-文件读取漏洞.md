---
title: 卓软计量业务管理平台 /HuameiMeasure/image.ashx 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 卓软计量业务管理平台
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A7HXaOgh_emwBsVTM6JxH8vSZWpejpyERmzt-bpS41ZRncCqT60jOl1NBkfT3JKldTUhByWpWTacReIRBA9BjSweKpvgkMGRZenjgmv7kLbM3dyh-tPWMz-a5k2Zhbd7fLYe0DHb
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8D%8E%E7%BE%8E%E5%8D%93%E8%BD%AF/%E5%8D%93%E8%BD%AF%E8%AE%A1%E9%87%8F%E4%B8%9A%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0image.ashx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3593108.html
- https://cn-sec.com/archives/3655938.html
- http://cn-sec.com/archives/3563897.html
- https://www.ddpoc.com/DVB-2024-8617.html
---

# 卓软计量业务管理平台 /HuameiMeasure/image.ashx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A7HXaOgh_emwBsVTM6JxH8vSZWpejpyERmzt-bpS41ZRncCqT60jOl1NBkfT3JKldTUhByWpWTacReIRBA9BjSweKpvgkMGRZenjgmv7kLbM3dyh-tPWMz-a5k2Zhbd7fLYe0DHb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：卓软计量业务管理平台
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

卓软计量业务管理平台的 image.ashx 接口存在任意文件读取漏洞，未经身份验证的攻击者可以通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件），从而导致敏感信息泄露，严重威胁系统安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8D%8E%E7%BE%8E%E5%8D%93%E8%BD%AF/%E5%8D%93%E8%BD%AF%E8%AE%A1%E9%87%8F%E4%B8%9A%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0image.ashx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3593108.html
- https://cn-sec.com/archives/3655938.html
- http://cn-sec.com/archives/3563897.html
- https://www.ddpoc.com/DVB-2024-8617.html
