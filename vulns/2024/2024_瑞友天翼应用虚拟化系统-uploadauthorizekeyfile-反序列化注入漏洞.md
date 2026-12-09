---
title: 瑞友天翼应用虚拟化系统 uploadAuthorizeKeyFile 反序列化注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 瑞友天翼
product: 瑞友天翼应用虚拟化系统
published: '2024-05-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C3vLoI4rhpUm0L9cu4N6u9z4uOdPNZQ2KBMtDcxAsQhLO6Y7Jvg0VKPpH1MxCII6tp8yB0CYFLF3GzAC4DEmmVYUqyqNr2khJfAmwi23rONHJfHlGIQ73Zn6n3hmK8ohLx25PwIWc0ZJS_ZI
references:
- https://y4tacker.github.io/2024/05/07/year/2024/5/%E6%B5%85%E6%9E%90%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/
- https://drun1baby.top/2024/06/07/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-V7-0-5-1-%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://github.com/hkxueqi/realor-sql-Injection-exp
- https://blog.csdn.net/qq_41904294/article/details/130231497
- https://download.sangfor.com.cn/29f75a1788f64a16879228f4e914eb48.pdf
- https://zhi.oscs1024.com/42901.html
- https://www.h3c.com/cn/d_202305/1844486_30003_0.htm
- https://www.yijinglab.com/specialized/20230425155642
- https://cn-sec.com/archives/2741760.html
- https://zone.huoxian.cn/d/2738
---

# 瑞友天翼应用虚拟化系统 uploadAuthorizeKeyFile 反序列化注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C3vLoI4rhpUm0L9cu4N6u9z4uOdPNZQ2KBMtDcxAsQhLO6Y7Jvg0VKPpH1MxCII6tp8yB0CYFLF3GzAC4DEmmVYUqyqNr2khJfAmwi23rONHJfHlGIQ73Zn6n3hmK8ohLx25PwIWc0ZJS_ZI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：瑞友天翼应用虚拟化系统
- **收录日期**：2024-05-21
- **PoC 状态**：Not yet public

## 描述

瑞友天翼应用虚拟化系统旧版本中，存在反序列化漏洞，攻击中可利用该漏洞写入恶意文件，控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://y4tacker.github.io/2024/05/07/year/2024/5/%E6%B5%85%E6%9E%90%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/
- https://drun1baby.top/2024/06/07/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-V7-0-5-1-%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://github.com/hkxueqi/realor-sql-Injection-exp
- https://blog.csdn.net/qq_41904294/article/details/130231497
- https://download.sangfor.com.cn/29f75a1788f64a16879228f4e914eb48.pdf
- https://zhi.oscs1024.com/42901.html
- https://www.h3c.com/cn/d_202305/1844486_30003_0.htm
- https://www.yijinglab.com/specialized/20230425155642
- https://cn-sec.com/archives/2741760.html
- https://zone.huoxian.cn/d/2738
