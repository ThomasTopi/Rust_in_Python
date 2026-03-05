use pyo3::prelude::*;

#[pyfunction]
fn rust_counter() -> PyResult<u128> {
    let mut total: u128 = 0;
    for i in 0..10_000_000u128 {
        total += i;
    }
    Ok(total)
}

#[pymodule]
fn rust_to_python(_py: Python, m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(rust_counter, m)?)?;
    Ok(())
}
